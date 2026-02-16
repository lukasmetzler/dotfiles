#!/usr/bin/env python3
# filepath: ~/.config/waybar/scripts/mediaplayer.py

import gi
gi.require_version('Playerctl', '2.0')
from gi.repository import Playerctl, GLib
import json
import sys

def get_player_icon(player_name):
    icons = {
        'spotify': '󰓇',
        'firefox': '󰈹',
        'chromium': '󰊯',
        'vlc': '󰕼',
        'mpv': '󰐌',
    }
    return icons.get(player_name.lower(), '󰎈')

def on_metadata(*args):
    output_data()

def on_playback_status(*args):
    output_data()

def output_data():
    try:
        manager = Playerctl.PlayerManager()
        players = manager.props.player_names
        
        if not players:
            print(json.dumps({"text": "", "class": "stopped"}))
            sys.stdout.flush()
            return
        
        # Get the first available player
        player_name = players[0].name
        player = Playerctl.Player.new_from_name(players[0])
        
        status = player.props.playback_status
        artist = player.get_artist() or ""
        title = player.get_title() or ""
        
        if not title:
            print(json.dumps({"text": "", "class": "stopped"}))
            sys.stdout.flush()
            return
        
        icon = get_player_icon(player_name)
        
        # Truncate if too long
        if len(title) > 30:
            title = title[:27] + "..."
        if len(artist) > 20:
            artist = artist[:17] + "..."
        
        if artist:
            text = f"{icon}  {artist} - {title}"
        else:
            text = f"{icon}  {title}"
        
        status_class = "playing" if status == Playerctl.PlaybackStatus.PLAYING else "paused"
        
        # Add player-specific class
        player_class = player_name.lower()
        
        output = {
            "text": text,
            "class": f"{status_class} {player_class}",
            "tooltip": f"{player_name}: {artist} - {title}" if artist else f"{player_name}: {title}"
        }
        
        print(json.dumps(output))
        sys.stdout.flush()
        
    except Exception as e:
        print(json.dumps({"text": "", "class": "stopped"}))
        sys.stdout.flush()

def main():
    manager = Playerctl.PlayerManager()
    
    def on_name_appeared(manager, name):
        player = Playerctl.Player.new_from_name(name)
        player.connect('metadata', on_metadata)
        player.connect('playback-status', on_playback_status)
        manager.manage_player(player)
        output_data()
    
    def on_name_vanished(manager, name):
        output_data()
    
    manager.connect('name-appeared', on_name_appeared)
    manager.connect('name-vanished', on_name_vanished)
    
    # Initial setup for existing players
    for name in manager.props.player_names:
        on_name_appeared(manager, name)
    
    # Initial output
    output_data()
    
    # Run main loop
    loop = GLib.MainLoop()
    loop.run()

if __name__ == "__main__":
    main()