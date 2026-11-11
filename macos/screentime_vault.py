
import secrets
import subprocess
import time
import math
import shutil
from pathlib import Path
from datetime import datetime

# 1. Choose the unlock date and time.
date_text = input(
    "Enter the unlock time (YYYY-MM-DD HH:MM:SS): "
).strip()

target = datetime.strptime(
    date_text, "%Y-%m-%d %H:%M:%S"
)

# Calculate the remaining seconds in the Mac's local time zone.
seconds = math.ceil(
    time.mktime(target.timetuple()) - time.time()
)

if seconds <= 0:
    raise SystemExit("The unlock time must be in the future.")

# 2. Generate a random four-digit passcode.
pin = f"{secrets.randbelow(10000):04d}"

# 3. Save the encrypted passcode on the Desktop.
file = (
    Path.home()
    / "Desktop"
    / f"screentime-{datetime.now():%Y%m%d-%H%M%S}.txt"
)

# 4. Encrypt the passcode with drand.
tle = shutil.which("tle") or str(
    Path.home() / "go" / "bin" / "tle"
)

subprocess.run(
    [
        tle,
        "-e",
        "-a",
        "-D",
        f"{seconds}s",
        "-o",
        str(file),
    ],
    input=pin.encode("ascii"),
    check=True,
    stdout=subprocess.DEVNULL,
)

print("Passcode encrypted.")
print(f"Chosen unlock time: {date_text}")
print(f"Encrypted file: {file}")

# 5. Enter the new Screen Time passcode twice.
# Send the passcode through standard input.
jxa = r"""
ObjC.import('Foundation');

function run() {
    var data =
        $.NSFileHandle.fileHandleWithStandardInput
        .readDataToEndOfFile;

    var pin = ObjC.unwrap(
        $.NSString.alloc.initWithDataEncoding(
            data,
            $.NSUTF8StringEncoding
        )
    );

    var settings = Application('System Settings');
    settings.activate();

    $.NSThread.sleepForTimeInterval(2);

    var se = Application('System Events');

    // Enter the new passcode.
    se.keystroke(pin);

    $.NSThread.sleepForTimeInterval(1.5);

    // Confirm the passcode.
    se.keystroke(pin);
}
"""

subprocess.run(
    [
        "osascript",
        "-l",
        "JavaScript",
        "-e",
        jxa,
    ],
    input=pin.encode("ascii"),
    check=True,
    stdout=subprocess.DEVNULL,
)

print("Passcode input sent twice. Check System Settings to confirm the change.")
