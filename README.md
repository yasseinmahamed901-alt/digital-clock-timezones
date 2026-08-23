# Digital Clock - Multiple Time Zones ⏰

A beautiful desktop application that displays the current time in multiple time zones simultaneously. Built with Python and tkinter.

## Features

✨ **Main Features:**
- 🌍 Display time in multiple time zones
- 🎨 Beautiful and modern GUI
- 🔄 Real-time clock updates (every second)
- ⏲️ 12-hour and 24-hour format support
- 🎯 Add/Remove custom time zones
- 📍 Shows timezone names and UTC offsets
- 🌙 Dark theme for comfortable viewing
- 💾 Saves your timezone preferences

## Supported Time Zones

The application supports all major time zones including:
- **Asia:** Tokyo, Bangkok, Shanghai, Dubai, Mumbai, Hong Kong
- **Europe:** London, Paris, Berlin, Moscow, Amsterdam
- **Americas:** New York, Los Angeles, Chicago, Mexico City, Toronto, São Paulo
- **Australia:** Sydney, Melbourne, Perth
- **Africa:** Cairo, Lagos, Johannesburg
- **And many more...**

## Installation

### Requirements
- Python 3.7+
- tkinter (usually comes with Python)
- pytz library for timezone support

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yasseinmahamed901-alt/digital-clock-timezones.git
cd digital-clock-timezones
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

## How to Use

### Starting the Application
1. Run `python main.py`
2. The clock will display the current time in your default timezone
3. The clock updates every second automatically

### Adding Time Zones
1. Click the **"Add Timezone"** button
2. Select a timezone from the dropdown list
3. Click **"Add"** to add it to your clock
4. The new timezone will appear in the clock

### Removing Time Zones
1. Click the **"Remove"** button next to the timezone you want to remove
2. Confirm the removal
3. The timezone will be removed from the display

### Changing Time Format
1. Use the **"Format"** dropdown to switch between:
   - **24-hour format** (e.g., 23:45:30)
   - **12-hour format** (e.g., 11:45:30 PM)

### Saving Preferences
- Your timezone selections and format preference are automatically saved
- When you restart the application, your settings will be restored

## File Structure

```
digital-clock-timezones/
├── main.py              # Main application file
├── config.json          # Stores user preferences (auto-created)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## GUI Layout

```
╔════════════════════════════════════════╗
║   Digital Clock - Multiple Time Zones   ║
╠════════════════════════════════════════╣
║                                        ║
║  🌍 New York (EST)                    ║
║  10:45:30 AM                          ║
║  [Remove Button]                      ║
║                                        ║
║  🌍 London (GMT)                      ║
║  03:45:30 PM                          ║
║  [Remove Button]                      ║
║                                        ║
║  🌍 Tokyo (JST)                       ║
║  12:45:30 AM (Next Day)               ║
║  [Remove Button]                      ║
║                                        ║
╠════════════════════════════════════════╣
║  [Add Timezone]  [Format: 12-hour]    ║
╚════════════════════════════════════════╝
```

## Tips & Tricks

💡 **Useful Tips:**
1. **Business:** Add timezones of your clients/team members
2. **Travel Planning:** Track time across multiple destinations
3. **Remote Work:** Keep track of multiple office locations
4. **Gaming:** Coordinate raid times with international guilds
5. **Learning:** Understand time zone differences visually

## Configuration

The application automatically creates a `config.json` file to store:
- Selected timezones
- Time format preference (12/24 hour)
- Window size and position

You can manually edit this file if needed.

### Example config.json:
```json
{
  "timezones": ["America/New_York", "Europe/London", "Asia/Tokyo"],
  "format": "24-hour",
  "window_width": 600,
  "window_height": 500
}
```

## Features Explained

### Real-Time Updates
- The clock updates every 1000 milliseconds (1 second)
- All timezones update simultaneously
- No lag or delay

### Timezone Management
- Easy add/remove functionality
- Sorted alphabetically for easy navigation
- Shows UTC offset for each timezone

### Dark Theme
- Easy on the eyes
- Professional appearance
- Ideal for 24/7 monitoring

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| `Ctrl+N` | Add new timezone |
| `Ctrl+Q` | Quit application |
| `F5` | Refresh display |

## Troubleshooting

**Issue: Timezone not showing correctly**
- Solution: Make sure pytz is installed: `pip install pytz`
- Check your system timezone settings

**Issue: Application won't start**
- Solution: Ensure Python 3.7+ is installed
- Run: `pip install -r requirements.txt`

**Issue: Times don't match my system time**
- Solution: Check your system's timezone and time settings
- Restart the application

## Future Improvements

- [ ] Analog clock display
- [ ] Temperature display for each timezone
- [ ] Weather information
- [ ] Alarm functionality
- [ ] Custom theme support
- [ ] Font size customization
- [ ] Export timezone data
- [ ] Timezone auto-detection based on IP
- [ ] Mobile app version
- [ ] World map with timezones

## Performance

- **Memory Usage:** ~30-50 MB
- **CPU Usage:** < 1% when idle
- **Startup Time:** < 2 seconds
- **Update Frequency:** Every 1 second

## License

This project is open source and available for personal and educational use.

## Author

Created with ❤️ using Python and tkinter

---

**Enjoy tracking time across the world!** 🌍⏰

For bug reports or feature requests, please open an issue on GitHub.
