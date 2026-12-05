# تنظیمات i3

این پوشه کانفیگ شخصی i3 برای نشست X11 را نگه می‌دارد. مسیر فایل در مخزن با مسیر آن در پوشهٔ خانگی هماهنگ است.

## نصب روی Arch Linux

```sh
sudo pacman -S i3-wm xorg-server xorg-setxkbmap i3status i3lock xss-lock dmenu
```

برای اجرای خودکار برنامه‌های XDG از `dex` و برای آیکن NetworkManager از `network-manager-applet` استفاده می‌شود. کلیدهای صدا به `pactl` و یک سرور صوتی سازگار مثل PipeWire با `pipewire-pulse` نیاز دارند.

## نصب کانفیگ

از ریشهٔ مخزن اجرا کن. اگر کانفیگ قبلی وجود داشته باشد، یک نسخهٔ پشتیبان با نام یکتا در همان پوشه می‌سازد.

```sh
mkdir -p ~/.config/i3
if [ -f ~/.config/i3/config ]; then
    backup="$(mktemp ~/.config/i3/config.before-dotfiles.XXXXXX)"
    cp ~/.config/i3/config "$backup"
fi
cp i3/.config/i3/config ~/.config/i3/config
```

در صفحهٔ ورود نشست **i3** را انتخاب کن. اگر داخل i3 هستی، با `i3-msg reload` کانفیگ را دوباره بارگذاری کن. برنامه‌های شروع نشست در ورود بعدی اجرا می‌شوند.

[راهنمای فارسی میانبرها](hot_key.md)
