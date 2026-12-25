# 100-percent-focus

A personal setup that blocks distracting apps and websites during focus time while keeping study, work, and essential services available.

## The existing setup

### iPhone and iPad supervision

I use Apple's supervised mode. The profile in `ios/` sets the DNS server and limits which apps and websites I can use.

I export my iMazing organization file, which includes the supervision certificate. I save it in an encrypted archive in iCloud, then remove the organization from iMazing on my Mac.

### Mac curfew

The script in `macos/night_guard.sh` checks the time. Between 23:30 and 06:30, it opens `curfew.app`. The accompanying `launchd` file runs the check every five minutes and when it loads. The script uses my Mac username and app path.

The script and the `launchd` file belong to `root`. I lock both with `uchg`. I need administrator access to unlock them before I can edit or delete them.

### Network rules

I also use Little Snitch on my Mac to control network access. I maintain those rules locally.

### Time-locked passwords

My Mac administrator password is 16 characters long, with the characters arranged in random order. I can type it myself without memorizing it. I lock it in drand Timevault until a time I choose. That keeps me from using the password to turn off the curfew early.

The script below handles the separate four-digit Screen Time passcode.

## Why the Mac generates the Screen Time passcode

I want to choose my limits and the end of a focus period in advance. Knowing the passcode gives me a way to change those limits whenever I feel distracted. Choosing or typing the new passcode myself gives me a chance to remember it.

In this workflow, I choose the unlock date and time. The Mac generates a random four-digit passcode, encrypts it, and enters it into Screen Time twice. The terminal shows the unlock time and the encrypted file's location. This lets me set up the restriction myself while leaving the passcode to the computer.

The passcode can be decrypted after drand publishes the data needed to unlock it. drand publishes that data on its own schedule, even when the Mac's clock changes. [drand tlock](https://github.com/drand/tlock)

## Share Screen Time across Mac, iPhone, and iPad

Sign in to the same Apple Account on all three devices and turn on **Share Across Devices** in Screen Time on each one.

- On Mac, open **System Settings > Screen Time**.
- On iPhone and iPad, open **Settings > Screen Time**.

Screen Time settings and usage data can then sync between the devices. I use the Mac to set up the shared restrictions and generate the passcode. After changing it, check the limits on each device before starting the focus period. [Screen Time sharing](https://support.apple.com/guide/mac-help/wrp2jwrzghnm/mac)

### How I prevent early resets

I can [reset my Screen Time passcode](https://support.apple.com/102677) with the Apple Account I chose for recovery. The new code then syncs to all three devices.

I use separate random passwords for that Apple Account and its linked QQ Mail account. During focus periods, I block QQ Mail on my iPhone and Mac and limit access to the trusted phone number. NextDNS also blocks selected [Apple sign-in servers](https://support.apple.com/101555) on my iPhone.

When I tested this on my iPhone, I couldn’t reset the passcode through my Apple Account.

## Set up the script once

Use a Mac with Python 3, an internet connection, and drand's `tle` tool. With Go installed, run this in Terminal to install `tle`.

```sh
mkdir -p "$HOME/go/bin"
GOBIN="$HOME/go/bin" go install github.com/drand/tlock/cmd/tle@latest
"$HOME/go/bin/tle" --help
```

The Python script finds `tle` on your PATH or in `~/go/bin`. [tle installation](https://github.com/drand/tlock#install-or-build-the-cli)

For VS Code's terminal, enable **Visual Studio Code** under **System Settings > Privacy & Security > Accessibility**. Allow its requests to control System Events and System Settings when macOS asks.

## Start a focus period

1. Choose your Screen Time limits and turn on Share Across Devices.
2. On the Mac, open the Screen Time passcode change screen. Complete the current passcode or Touch ID check, then stop at the first field for the new four-digit passcode.
3. Open this repository folder in VS Code. Select **Terminal > New Terminal** and run the command below from the repository root.

   ```sh
   python3 macos/screentime_vault.py
   ```

4. At the prompt, enter a future date and time using `YYYY-MM-DD HH:MM:SS`. For example, `2026-12-01 22:30:45` means 1 December 2026 at 22:30:45 in the Mac's local time zone. Replace it with your chosen time and press Enter.
5. The script saves the encrypted passcode on the Desktop as `screentime-<timestamp>.txt`, then switches to System Settings and types the passcode twice.
6. Confirm that System Settings accepted the new passcode. Check the limits on your iPhone and iPad, and keep the TXT file for recovery when the time arrives.

For the next focus period, repeat steps 1–6 and enter the new unlock time at the prompt. Each run creates a new passcode and encrypted file.

## Get the passcode when the time arrives

Use the file path printed by the script. In Terminal, type `"$HOME/go/bin/tle" -d `, drag the TXT file into the terminal to insert its path, and press Enter. The decrypted passcode appears in the terminal.

You can also open the TXT file in a text editor and paste its full contents into Timevault's decryption page, including its BEGIN and END lines. The file holds encrypted text. [Timevault](https://timevault.drand.love/), [Timevault compatibility](https://github.com/drand/timevault)

The script converts the chosen date into a duration before starting `tle`. Program startup and drand's beacon schedule affect the actual unlock time. Quicknet publishes a beacon every three seconds. [Quicknet](https://docs.drand.love/blog/2023/10/16/quicknet-is-live/)

## What to check before relying on it

The typing step relies on the new-passcode field having focus and on Screen Time moving to its confirmation field after four digits. The script reports that it sent the input. Confirming the change in System Settings is part of the setup.

The passcode exists in memory while the script runs.
