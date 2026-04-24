# X-Plane Setup Guide

## Installing X-Plane 12 Demo

1. Download from https://www.x-plane.com/desktop/try-it/
2. Install and launch
3. The demo is fully functional with a 15-minute session limit

## Loading the Cessna 172SP

1. From the main menu select **New Flight**
2. Aircraft: **Cessna 172SP Skyhawk** (pre-installed)
3. Location: any airport — **KAUS** (Austin-Bergstrom) is a good default
4. Weather: clear skies recommended for initial testing
5. Time: daytime
6. Click **Start Flight**

## UDP Configuration

X-Plane 12 listens for UDP commands on port **49000** by default. No configuration is needed for sending commands to X-Plane.

To receive data back, our scripts bind to port **49001** and use the RREF subscription protocol to request specific DataRef values.

## Verifying the Connection

With X-Plane running and the Cessna loaded:

```bash
python -m examples.connection_test
```

If working, you will see latitude, longitude, and altitude values updating in your terminal.

## Troubleshooting

**"Could not bind to port 49001"**
Another instance of your script is already running, or another program is using that port. Kill the other process.

**No data received**
- Make sure X-Plane is running and not paused
- Make sure the aircraft is loaded (not on the menu screen)
- Check your firewall is not blocking localhost UDP

**Values are all zero**
The DataRef names may be wrong. Double-check against the official DataRef list at https://developer.x-plane.com/datarefs/
