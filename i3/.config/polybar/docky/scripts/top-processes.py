#!/usr/bin/python3
import argparse
import os
from pathlib import Path
from time import monotonic

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, GLib, Gtk


def top_memory():
    processes = []
    for process in Path("/proc").iterdir():
        if not process.name.isdecimal():
            continue

        try:
            name = (process / "comm").read_text(errors="replace").strip()
            with (process / "smaps_rollup").open() as rollup:
                for line in rollup:
                    if line.startswith("Pss:"):
                        processes.append((int(process.name), name, int(line.split()[1]) / 1024))
                        break
        except OSError:
            # Other users' processes may be inaccessible, and processes can exit.
            continue

    return processes


def cpu_ticks():
    processes = {}
    for process in Path("/proc").iterdir():
        if not process.name.isdecimal():
            continue

        try:
            stat = (process / "stat").read_text(errors="replace")
        except OSError:
            continue

        # The command name may contain spaces and closing parentheses.
        command, fields = stat.rsplit(")", 1)
        name = command.split("(", 1)[1].replace("\n", " ")
        fields = fields.split()
        start_time = int(fields[19])
        ticks = int(fields[11]) + int(fields[12])
        processes[int(process.name), start_time] = (name, ticks)
    return processes


def cpu_sampler():
    ticks_per_second = os.sysconf("SC_CLK_TCK")
    previous_time = None
    previous_ticks = {}

    def sample():
        nonlocal previous_time, previous_ticks
        now = monotonic()
        current_ticks = cpu_ticks()
        rows = []
        if previous_time is not None:
            elapsed_ticks = (now - previous_time) * ticks_per_second
            for identity, (name, ticks) in current_ticks.items():
                if identity in previous_ticks:
                    used = ticks - previous_ticks[identity][1]
                    rows.append((identity[0], name, 100 * used / elapsed_ticks))
        previous_time = now
        previous_ticks = current_ticks
        return rows

    return sample


def close_on_escape(window, event):
    if event.keyval == Gdk.KEY_Escape:
        window.close()
        return True
    return False


def main(mode):
    sample = cpu_sampler() if mode == "cpu" else top_memory
    title = "Top CPU usage" if mode == "cpu" else "Top RAM usage (PSS)"
    metric = "CPU (%)" if mode == "cpu" else "PSS (MiB)"
    empty_message = "No readable CPU samples" if mode == "cpu" else "No readable process memory"
    window = Gtk.Window(title=title)
    window.set_type_hint(Gdk.WindowTypeHint.DIALOG)
    window.set_position(Gtk.WindowPosition.MOUSE)
    window.set_keep_above(True)
    window.set_skip_taskbar_hint(True)
    window.set_default_size(360, 340)
    window.connect("focus-out-event", lambda widget, _event: widget.close())
    window.connect("key-press-event", close_on_escape)

    content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8, margin=12)
    window.add(content)
    controls = Gtk.Box(spacing=8)
    content.pack_start(controls, False, False, 0)
    controls.pack_start(Gtk.Label(label="Show top"), False, False, 0)
    limit = Gtk.SpinButton.new_with_range(1, 2147483647, 1)
    limit.set_numeric(True)
    limit.set_value(10)
    limit.set_width_chars(4)
    controls.pack_start(limit, False, False, 0)
    live = Gtk.CheckButton(label="Live")
    live.set_active(True)
    controls.pack_end(live, False, False, 0)

    model = Gtk.ListStore(int, str, str)
    table = Gtk.TreeView(model=model, enable_search=False)
    for index, title in enumerate(("PID", "Process", metric)):
        cell = Gtk.CellRendererText(xalign=0 if index == 1 else 1)
        column = Gtk.TreeViewColumn(title, cell, text=index)
        column.set_expand(index == 1)
        table.append_column(column)

    scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER)
    scroll.add(table)
    content.pack_start(scroll, True, True, 0)
    status = Gtk.Label(label=empty_message)
    content.pack_start(status, False, False, 0)
    rows = []
    timer = None
    measuring_first_cpu_sample = mode == "cpu"

    def render(*_args):
        model.clear()
        for pid, name, value in rows[:limit.get_value_as_int()]:
            model.append((pid, name, f"{value:.1f}"))
        status.set_visible(not rows)

    def refresh(initial=False):
        nonlocal rows
        rows = sorted(sample(), key=lambda row: (-row[2], row[0]))
        status.set_text("Measuring CPU usage…" if initial and mode == "cpu" else empty_message)
        render()

    def tick():
        nonlocal timer, measuring_first_cpu_sample
        refresh()
        measuring_first_cpu_sample = False
        if live.get_active():
            return GLib.SOURCE_CONTINUE
        timer = None
        return GLib.SOURCE_REMOVE

    def stop_timer():
        nonlocal timer
        if timer is not None:
            GLib.source_remove(timer)
            timer = None

    def toggle_live(button):
        nonlocal timer, sample
        if not button.get_active():
            # CPU needs two readings even when Live is turned off immediately.
            if not measuring_first_cpu_sample:
                stop_timer()
        elif timer is None:
            if mode == "cpu":
                sample = cpu_sampler()
                sample()
            else:
                refresh()
            timer = GLib.timeout_add(1000, tick)

    limit.connect("value-changed", render)
    live.connect("toggled", toggle_live)

    def close(_window):
        stop_timer()
        Gtk.main_quit()

    window.connect("destroy", close)
    window.show_all()
    refresh(initial=True)
    timer = GLib.timeout_add(1000, tick)
    Gtk.main()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=("memory", "cpu"))
    main(parser.parse_args().mode)
