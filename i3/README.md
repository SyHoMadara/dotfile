# تنظیمات i3

این پوشه کانفیگ شخصی i3 برای نشست X11 را نگه می‌دارد. مسیر فایل در مخزن با مسیر آن در پوشهٔ خانگی هماهنگ است.

## نصب روی Arch Linux

```sh
sudo pacman -S i3-wm xorg-server xorg-setxkbmap i3status i3lock xss-lock dmenu xxkb jq
```

برای اجرای خودکار برنامه‌های XDG از `dex` و برای آیکن NetworkManager از `network-manager-applet` استفاده می‌شود. کلیدهای صدا به `pactl` و یک سرور صوتی سازگار مثل PipeWire با `pipewire-pulse` نیاز دارند.

برای ثبت اسکرین‌شات با انتخاب ناحیه، بستهٔ `flameshot` را هم نصب کن. در تنظیمات عمومی Flameshot گزینهٔ **Use legacy X11 screenshot method** را فعال کن. همین گزینه را می‌شود با افزودن `useX11LegacyScreenshot=true` زیر بخش `[General]` در `~/.config/flameshot/flameshot.ini` فعال کرد. اگر Flameshot از قبل در حال اجراست، آن را دوباره راه‌اندازی کن.

## نصب کانفیگ

از ریشهٔ مخزن اجرا کن. اگر کانفیگ قبلی وجود داشته باشد، یک نسخهٔ پشتیبان با نام یکتا در همان پوشه می‌سازد.

```sh
mkdir -p ~/.config/i3
if [ -f ~/.config/i3/config ]; then
    backup="$(mktemp ~/.config/i3/config.before-dotfiles.XXXXXX)"
    cp ~/.config/i3/config "$backup"
fi
cp i3/.config/i3/config ~/.config/i3/config
install -m 755 i3/.config/i3/cycle-app-windows ~/.config/i3/cycle-app-windows
```

در صفحهٔ ورود نشست **i3** را انتخاب کن. اگر داخل i3 هستی، با `i3-msg reload` کانفیگ را دوباره بارگذاری کن. برنامه‌های شروع نشست در ورود بعدی اجرا می‌شوند.

## پیش‌فرض دائمی چیدمان کیبورد در Xorg

برای اینکه Xorg هنگام شناسایی کیبورد هر دو چیدمان را بارگذاری کند، این دستور را اجرا کن:

```sh
sudo localectl --no-convert set-x11-keymap us,ir pc105 "" grp:win_space_toggle
```

تنظیم برای کل Xorg ذخیره می‌شود و بعد از راه‌اندازی دوباره هم باقی می‌ماند. انگلیسی چیدمان اولیه است و فارسی هم برای جابه‌جایی در دسترس است. گزینهٔ `--no-convert` تنظیم کنسول متنی (TTY) را حفظ می‌کند. برای اعمال تنظیم در نشست گرافیکی، یک‌بار خارج شو و دوباره وارد i3 شو.

i3 در شروع نشست `xxkb` را اجرا می‌کند تا چیدمان هر پنجره جداگانه به خاطر سپرده شود. پنجرهٔ جدید با انگلیسی شروع می‌شود و با برگشتن به پنجرهٔ قبلی، چیدمان آخر آن برمی‌گردد.

[راهنمای فارسی میانبرها](hot_key.md)
