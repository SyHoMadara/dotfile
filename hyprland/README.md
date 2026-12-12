# Hyprland

![Hyprland with Noctalia, Konsole, and Firefox](../images/hyprland.png)

Copy the Lua configuration from the repository root:

```sh
mkdir -p ~/.config/hypr
cp -i hyprland/.config/hypr/hyprland.lua ~/.config/hypr/
hyprctl reload
```

- **Win + Space** switches between English (US) and Persian. English is the first layout.
- `GDK_DPI_SCALE=1` uses the base text scale in GTK applications that honor it. Reopen apps to pick up environment changes.
- See [Fontconfig](../fontconfig/README.md) for Vazirmatn and Vazir Code fallback fonts.

## Shared SSH agent

On Arch Linux, install GCR and enable its socket once per user.

```sh
sudo pacman -S --needed gcr-4 openssh
systemctl --user enable --now gcr-ssh-agent.socket
```

Hyprland sets `SSH_AUTH_SOCK` to `$XDG_RUNTIME_DIR/gcr/ssh` at login. To use the agent in an existing shell, run the following commands.

```sh
export SSH_AUTH_SOCK="$XDG_RUNTIME_DIR/gcr/ssh"
ssh-add -l
```

GCR can list public keys before unlocking them. Run `ssh-add ~/.ssh/id_rsa` to unlock that key explicitly. Terminals sharing the agent can reuse unlocked keys. Server account passwords are separate.

## Per-window keyboard layout

Install the layout manager from the AUR:

```sh
yay -S --needed hyprland-per-window-layout
```

On login, Hyprland selects the first layout (English) before starting the manager. Use **Win + Space** to change the active window's layout. The manager restores that layout when you return to the window.

## Display scale

In [hyprland.lua](.config/hypr/hyprland.lua), edit `scale` in the `hl.monitor({ ... })` block under **MONITORS**. The saved setting is `1.1` (110%). Use `1.0` for 100% or `1.2` for 120%. The rule applies to all outputs because `output` is empty.

The config sets `debug.disable_scale_checks` to allow 110% on a 1920×1080 display. You can remove that setting when using a scale that produces whole logical pixels, such as 100% or 120% on this display.

For a local change, edit `~/.config/hypr/hyprland.lua`. To keep the change in your dotfiles, update the repository copy too. Apply and verify from a terminal in Hyprland:

```sh
hyprctl reload
hyprctl monitors
```

Check the `scale:` line for your display. Monitor scale affects the whole window, including buttons and text. `GDK_DPI_SCALE` above controls GTK text separately.

## i3 shortcuts

Alt is the main modifier.

| Shortcut | Action |
| --- | --- |
| Alt + D | Open Hyprlauncher |
| Tap left Win | Open or close the Noctalia launcher |
| Win + V | Open or close Noctalia clipboard history |
| Win + C | Toggle Noctalia Caffeine (idle inhibitor) |
| Win + L | Lock the session with Noctalia |
| Alt + W | Toggle a tabbed group for the focused window |
| Alt + 1–9, Alt + 0 | Switch to workspaces 1–9 and 10 |
| Alt + arrow keys | Focus a window in that direction. Left and right cycle through tabs first when focused on a group. |
| Alt + Ctrl + Left / Right | Move the active tab left or right within its group |
| Alt + Shift + arrow keys | Move the focused window in that direction, including into or out of a group |
| Alt + Enter | Open Konsole |
| Alt + F | Toggle fullscreen for the focused window |
| Alt + R | Enter resize mode. Use arrow keys to resize and Esc or Enter to exit. |
| Alt + M | Log out of Hyprland |
| Print Screen | Select and annotate a screenshot in Flameshot |

For Flameshot on Arch, install the Wayland screenshot portal and its capture tool:

```sh
sudo pacman -S --needed flameshot qt6-wayland xdg-desktop-portal-hyprland grim
systemctl --user restart xdg-desktop-portal.service
```

## Noctalia

Install Noctalia and the font used by the bar:

```sh
sudo pacman -S --needed noctalia ttf-jetbrains-mono-nerd
```

From the repository root, copy the saved Noctalia configuration:

```sh
mkdir -p ~/.config/noctalia/templates
cp -i hyprland/.config/noctalia/config.toml ~/.config/noctalia/
cp -i hyprland/.config/noctalia/templates/group-tabs.lua.tmpl ~/.config/noctalia/templates/
noctalia config validate
```

The snapshot includes the selected palette, full-width bar, widget layout, Control Center, and popup settings. Noctalia loads user config before overrides saved by its Settings app. On an existing setup, Settings overrides in `~/.local/state/noctalia/settings.toml` can take precedence.
The Noctalia clock uses `{:%y/%m/%d %H:%M}` to display the date and 24-hour time.
If a community palette is unavailable on a fresh install, open Noctalia Settings and select the palette named by `community_palette` in the saved config.

Hyprland launches Noctalia at the next login. To start it manually in an existing session, run `noctalia`.

Noctalia generates `~/.config/hypr/noctalia-group-tabs.lua` when it applies a palette, then reloads Hyprland. The rounded group tabs and their borders follow the current palette. If Noctalia is already running, run `noctalia msg templates-apply` once after copying the files.

To restore the same application icons, install the Candy Icons theme bundled in this repository and select it through GSettings:

```sh
mkdir -p ~/.local/share/icons
cp -an gnome/icon/candy-icons ~/.local/share/icons/
gsettings set org.gnome.desktop.interface icon-theme candy-icons
```

Use Noctalia Settings to choose a built-in or community palette, or generate colors from your wallpaper. Open **Bar → Bar Widgets** to arrange widgets and group them into capsules. See the [Noctalia documentation](https://docs.noctalia.dev/noctalia/v5.6.0/).

To refresh the snapshot after changing Noctalia settings, run the following from the repository root:

```sh
noctalia config export merged --credentials omit > hyprland/.config/noctalia/config.toml
noctalia config validate hyprland/.config/noctalia/config.toml
```
