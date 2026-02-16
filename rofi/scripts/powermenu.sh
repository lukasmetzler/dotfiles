#!/usr/bin/env bash

# One Dark Power Menu for Rofi

# Options
lock="󰌾  Lock"
suspend="󰤄  Sleep"
hibernate="󰒲  Hibernate"
reboot="󰜉  Restart"
shutdown="󰐥  Shutdown"
logout="󰍃  Logout"

# Rofi command
rofi_cmd() {
    rofi -dmenu -theme ~/.config/rofi/themes/powermenu.rasi
}

# Pass options to rofi
run_rofi() {
    echo -e "$lock\n$suspend\n$hibernate\n$reboot\n$shutdown\n$logout" | rofi_cmd
}

# Get selection and execute
chosen="$(run_rofi)"

case "$chosen" in
    "$lock")
        hyprlock
        ;;
    "$suspend")
        systemctl suspend
        ;;
    "$hibernate")
        systemctl hibernate
        ;;
    "$reboot")
        systemctl reboot
        ;;
    "$shutdown")
        systemctl poweroff
        ;;
    "$logout")
        hyprctl dispatch exit
        ;;
esac
