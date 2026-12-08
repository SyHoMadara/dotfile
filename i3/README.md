# تنظیمات i3

این پوشه کانفیگ شخصی i3 برای نشست X11 را نگه می‌دارد. مسیر فایل در مخزن با مسیر آن در پوشهٔ خانگی هماهنگ است.

## نصب روی Arch Linux

```sh
sudo pacman -S i3-wm xorg-server xorg-setxkbmap xorg-xrdb i3status i3lock xss-lock dmenu xxkb jq rofi polybar networkmanager-dmenu copyq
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

## بزرگ‌نمایی فونت در X11

فایل `i3/.Xresources` بزرگ‌نمایی فونت را روی **۲۰٪** تنظیم می‌کند. اگر `~/.Xresources` نداری، آن را با `cp i3/.Xresources ~/.Xresources` نصب کن. اگر فایل را از قبل داری، مقدار `Xft.dpi: 115.2` را در همان فایل اضافه یا جایگزین کن.

صفحهٔ ورود GDM با ورود به نشست X11 این فایل را بارگذاری می‌کند. برای اعمال در نشست فعلی، `xrdb -nocpp -merge ~/.Xresources` را بزن و در صورت نیاز برنامه را دوباره باز کن. DPI نوار Docky جداگانه روی `115` تنظیم شده است.

## نصب Polybar با تم Docky

نسخهٔ ذخیره‌شدهٔ Docky با پالت **Cyan Dark** بالای صفحه و در تمام عرض نمایش داده می‌شود. از ریشهٔ مخزن اجرا کن. اگر از قبل کانفیگ Docky داری، قبل از کپی از آن پشتیبان بگیر.

نوار درصد مصرف و دمای CPU، مقدار رم مصرف‌شده، روشنایی، شارژ باتری و سرعت لحظه‌ای دانلود و آپلود وای‌فای را نشان می‌دهد. روی دستگاه دیگر، اگر ماژولی نمایش داده نشد، نام دستگاه‌ها را در `.config/polybar/docky/modules.ini` بررسی کن. این نسخه از `intel_backlight` برای روشنایی، `BAT0` و `AC0` برای باتری و آداپتور، و `wlan0` برای وای‌فای استفاده می‌کند.

برای باز کردن اسلایدر با کلیک روی روشنایی و تنظیمات گرافیکی انرژی با کلیک روی باتری، این بسته‌ها را هم نصب کن:

```sh
sudo pacman -S gtk3 python-gobject brightnessctl xfce4-power-manager
```

جابه‌جایی اسلایدر روشنایی را همان لحظه تغییر می‌دهد. کنار آیکن باتری هم درصد شارژ نمایش داده می‌شود.

با کلیک روی RAM یا CPU، یک پنجرهٔ کوچک نام، PID و میزان مصرف پردازه‌ها را نشان می‌دهد و هر ثانیه به‌روز می‌شود. RAM بر اساس PSS و CPU بر اساس مصرف پردازه در بازهٔ نمونه‌گیری نمایش داده می‌شود. در پنجرهٔ CPU، مصرف کامل یک هسته برابر ۱۰۰٪ است. مقدار **Show top** به‌صورت پیش‌فرض ۱۰ است. عدد را تایپ کن و Enter بزن تا تعداد ردیف‌ها تغییر کند. پنجره را با `Esc` یا کلیک بیرون از آن ببند.

گزینهٔ **Live** به‌صورت پیش‌فرض روشن است. با خاموش کردن آن، آخرین نمونه روی صفحه می‌ماند و نمونه‌گیری متوقف می‌شود. اگر پیش از آماده شدن اولین نمونهٔ CPU آن را خاموش کنی، اولین نمونه کامل می‌شود و همان یک نتیجه روی صفحه می‌ماند.

```sh
mkdir -p ~/.config/polybar/docky ~/.local/share/fonts/polybar-docky
cp -a i3/.config/polybar/docky/. ~/.config/polybar/docky/

docky_source=https://raw.githubusercontent.com/adi1090x/polybar-themes/7735b96afd72f835c7c909599265fb431886d7c0/fonts
curl -fL "$docky_source/iosevka_nerd_font.ttf" -o ~/.local/share/fonts/polybar-docky/iosevka_nerd_font.ttf
curl -fL "$docky_source/feather.ttf" -o ~/.local/share/fonts/polybar-docky/feather.ttf
fc-cache -f ~/.local/share/fonts/polybar-docky
```

کانفیگ i3 در ورود بعدی Docky و نوار تب‌های پایین را خودکار اجرا می‌کند. برای تست دستی قبل از ورود دوباره، این دستور را اجرا کن و برای بستن تست `Ctrl + C` بزن.

```sh
polybar -c ~/.config/polybar/docky/config.ini main
```

برای انتخاب رنگ از منوی خود نوار، روی آیکن پر کلیک کن. گزینهٔ **cyan-dark** پس‌زمینهٔ `#1F1F1F` و رنگ تأکیدی `#00ACC1` را اعمال می‌کند. برای اعمال مستقیم پالت از ترمینال داخل i3 بزن:

```sh
bash ~/.config/polybar/docky/scripts/colors-dark.sh --cyan
```

### نوار تب‌های پایین

نوار پایین با `tabs.ini` از همان پوشهٔ Docky اجرا می‌شود. در حالت `tabbed`، عنوان‌ها وسط نوار و به ترتیب تب‌های گروه فعلی i3 نمایش داده می‌شوند. روی هر عنوان کلیک کن تا به پنجره بروی. نوار با رویدادهای پنجره و فضای کاری به‌روز می‌شود. فونت عنوان‌های خود i3 روی صفر است تا تب‌های بالا به یک خط باریک تبدیل شوند. برای فونت نوار پایین، [JetBrains Mono Nerd Font را نصب کن](../konsole/README.md#english-and-icons-jetbrains-mono-nerd-font).

برای اجرای دستی نوار پایین در نشست فعلی، اگر از قبل اجرا نشده، بزن:

```sh
polybar --reload -c ~/.config/polybar/docky/tabs.ini window-tabs
```

### اعمال تغییرات Polybar

برای تغییر رنگ، فایل `colors.ini` و برای تغییر اندازه، موقعیت یا ماژول‌ها، فایل `config.ini` را در پوشهٔ تم فعال زیر `~/.config/polybar/` ویرایش کن. بعد از ذخیره، برای بارگذاری دوباره بزن:

```sh
polybar-msg cmd restart
```

اگر تغییر را در نسخهٔ dotfiles انجام دادی، اول فایل ویرایش‌شده را به مسیر متناظر زیر `~/.config/polybar/` کپی کن، بعد دستور بالا را بزن. برای تغییر دستور اجرای Polybar در کانفیگ i3، کانفیگ i3 را کپی کن و یک‌بار از نشست خارج شو و دوباره وارد شو تا دستور شروع نشست اجرا شود.

تم از پروژهٔ [Polybar Themes](https://github.com/adi1090x/polybar-themes/tree/7735b96afd72f835c7c909599265fb431886d7c0/simple/docky) گرفته شده. مجوز اصلی در [پوشهٔ Docky](.config/polybar/docky/LICENSE) قرار دارد.

### امتحان کردن Hack با رنگ Cyan Dark

Hack دو نوار بالا و پایین دارد و از همان فونت Iosevka Nerd Font استفاده می‌کند. اگر مخزن Polybar Themes را در `/tmp/polybar-themes` کلون کرده‌ای، از داخل نشست i3 بزن:

```sh
mkdir -p ~/.config/polybar/hack
cp -a /tmp/polybar-themes/simple/hack/. ~/.config/polybar/hack/
bash ~/.config/polybar/hack/launch.sh
bash ~/.config/polybar/hack/scripts/colors-dark.sh --cyan
```

اسکریپت اجرای Hack نوارهای فعال Polybar را می‌بندد و هر دو نوار Hack را باز می‌کند. پالت Cyan Dark در Hack همان رنگ تأکیدی `#00ACC1` را دارد و پس‌زمینه‌اش `#141C21` است.

برای برگشت به Docky در همین نشست بزن:

```sh
polybar-msg cmd quit
polybar --reload -c ~/.config/polybar/docky/config.ini main &
```

برای اجرای دائمی Hack، خط اجرای Docky را در کانفیگ i3 با خط زیر جایگزین کن و یک‌بار از نشست خارج شو و دوباره وارد شو:

```i3
exec --no-startup-id bash ~/.config/polybar/hack/launch.sh
```

## پیش‌فرض دائمی چیدمان کیبورد در Xorg

برای اینکه Xorg هنگام شناسایی کیبورد هر دو چیدمان را بارگذاری کند، این دستور را اجرا کن:

```sh
sudo localectl --no-convert set-x11-keymap us,ir pc105 "" grp:win_space_toggle
```

تنظیم برای کل Xorg ذخیره می‌شود و بعد از راه‌اندازی دوباره هم باقی می‌ماند. انگلیسی چیدمان اولیه است و فارسی هم برای جابه‌جایی در دسترس است. گزینهٔ `--no-convert` تنظیم کنسول متنی (TTY) را حفظ می‌کند. برای اعمال تنظیم در نشست گرافیکی، یک‌بار خارج شو و دوباره وارد i3 شو.

i3 در شروع نشست `xxkb` را اجرا می‌کند تا چیدمان هر پنجره جداگانه به خاطر سپرده شود. پنجرهٔ جدید با انگلیسی شروع می‌شود و با برگشتن به پنجرهٔ قبلی، چیدمان آخر آن برمی‌گردد.

[راهنمای فارسی میانبرها](hot_key.md)
