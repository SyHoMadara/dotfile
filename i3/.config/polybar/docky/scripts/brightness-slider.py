#!/usr/bin/python3
import subprocess

import gi

gi.require_version("Gtk", "3.0")
gi.require_version("Gdk", "3.0")
from gi.repository import Gdk, Gtk


def main():
    brightness = ["brightnessctl", "-d", "intel_backlight"]
    info = subprocess.check_output(brightness + ["-m", "info"], text=True)
    current = int(info.split(",")[3].rstrip("%"))

    window = Gtk.Window(title="Screen brightness")
    window.set_type_hint(Gdk.WindowTypeHint.DIALOG)
    window.set_position(Gtk.WindowPosition.MOUSE)
    window.set_keep_above(True)
    window.set_skip_taskbar_hint(True)
    window.set_default_size(280, -1)
    window.set_resizable(False)
    window.connect("destroy", Gtk.main_quit)
    window.connect("key-press-event", close_on_escape)

    content = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8, margin=12)
    window.add(content)
    slider = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, 1, 100, 1)
    slider.set_value(current)
    slider.connect("format-value", lambda _slider, value: f"{value:.0f}%")
    content.pack_start(slider, False, False, 0)
    error = Gtk.Label()

    def change_brightness(scale):
        value = int(scale.get_value())
        result = subprocess.run(
            brightness + ["-q", "set", f"{value}%"], capture_output=True, text=True
        )
        error.set_text(result.stderr.strip() if result.returncode else "")
        error.set_visible(bool(result.returncode))

    slider.connect("value-changed", change_brightness)
    content.pack_start(error, False, False, 0)
    window.show_all()
    error.hide()
    Gtk.main()


def close_on_escape(window, event):
    if event.keyval == Gdk.KEY_Escape:
        window.close()
        return True
    return False


if __name__ == "__main__":
    main()
