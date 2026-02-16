#!/usr/bin/env bash

## One Dark Rofi Launcher with Wallpaper Preview - Optimized

dir="$HOME/.config/rofi/launchers/type-2"
theme='style-onedark'
cache_file="$HOME/.config/rofi/current-wallpaper.png"
wallpaper_cache="$HOME/.config/rofi/.wallpaper-cache"

# Get current wallpaper from swww cache
if [ -f "$HOME/.cache/swww/eDP-1" ]; then
    wallpaper_path=$(cat "$HOME/.cache/swww/eDP-1" | sed 's/^[^/]*//')
elif [ -f "$HOME/.cache/swww/HDMI-A-1" ]; then
    wallpaper_path=$(cat "$HOME/.cache/swww/HDMI-A-1" | sed 's/^[^/]*//')
fi

# Only regenerate if wallpaper changed (faster startup)
if [ -n "$wallpaper_path" ] && [ -f "$wallpaper_path" ]; then
    current_hash=$(echo "$wallpaper_path" | md5sum | cut -d' ' -f1)
    cached_hash=$(cat "$wallpaper_cache" 2>/dev/null)
    
    if [ "$current_hash" != "$cached_hash" ] || [ ! -f "$cache_file" ]; then
        magick "$wallpaper_path" -resize 350x500^ -gravity center -extent 350x500 "$cache_file" 2>/dev/null &
        echo "$current_hash" > "$wallpaper_cache"
    fi
fi

## Run Rofi with performance options
rofi \
    -show drun \
    -theme "${dir}/${theme}.rasi" \
    -matching fuzzy \
    -sort \
    -sorting-method fzf
