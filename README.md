# 🎧 MP3 Converter

A tiny app that turns **M4A** (and most other audio files) into **MP3**.

It runs entirely on your own computer: your files are **never uploaded** anywhere.
It opens in your web browser, but it works offline.

---

## 1. Download the app

1. **[Click here to download MP3-Converter.zip](https://github.com/AmandaLXD/mp3-converter/releases/latest/download/MP3-Converter.zip)**
2. Wait for the download to finish.
3. Open your **Downloads** folder and double-click the zip to unzip it.
4. Move the unzipped **`mp3-converter`** folder somewhere easy to find, such as your **Desktop** or **Documents**.

---

## 2. One-time setup

The app uses a free tool called **ffmpeg** to do the conversion. You only need to install it once.

### On a Mac

1. Open the **Terminal** app. Press `⌘ Command` + `Space`, type **Terminal**, then press `Return`.
2. Copy this whole line, paste it into Terminal, and press `Return`:

   ```
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

   - It will ask for your **Mac login password**. As you type it, **nothing appears on screen**. That's normal. Type it and press `Return`.
   - Press `Return` again when it asks you to confirm.
   - It may take 5–15 minutes. Wait until you see **"Installation successful!"**
   - If it shows a **"Next steps"** section with commands to run, copy and paste each one, pressing `Return` after each.
3. Then paste this line and press `Return`:

   ```
   brew install ffmpeg
   ```

4. When it finishes, you can close Terminal. Setup is done. ✅

### On Windows

1. Click the **Start** button, type **Terminal** (or **PowerShell**), and open it.
2. Paste this line and press `Enter`:

   ```
   winget install -e --id Python.Python.3.12
   ```

3. Then paste this line and press `Enter`:

   ```
   winget install -e --id Gyan.FFmpeg
   ```

   Click **Yes** if Windows asks for permission, and type `Y` if it asks you to agree to terms.
4. **Close the Terminal window.** Setup is done. ✅

---

## 3. Using the converter (every time)

### On a Mac

1. Open the `mp3-converter` folder.
2. Double-click **`MP3 Converter.command`**.
3. A Terminal window opens, and then the converter opens in your browser.
   **Leave the Terminal window open** while you convert.

> **The first time only**, your Mac may say it *can't verify the app* or that it's *from an unidentified developer*. To allow it:
>
> 1. Click **Done** (or **OK**) on that message.
> 2. Open **System Settings** → **Privacy & Security**.
> 3. Scroll down. Next to *"MP3 Converter.command was blocked…"*, click **Open Anyway**, then confirm with your password.
>
> On older macOS versions, you can instead **right-click** the file, choose **Open**, then click **Open** again.
>
> After that, a normal double-click works.

### On Windows

1. Open the `mp3-converter` folder.
2. Double-click **`MP3 Converter (Windows).bat`**.
3. A black window opens, and then the converter opens in your browser.
   **Leave the black window open** while you convert.

> **The first time only**, Windows may show *"Windows protected your PC"*. Click **More info** → **Run anyway**.

### Converting a file

1. **Drop** your M4A file onto the box, or click the box to choose it.
2. Click **Convert to MP3**.
3. Click **Download**. The MP3 file goes to your **Downloads** folder.
4. To convert another file, click **Convert another file**.

When you're finished, close the Terminal (Mac) or black (Windows) window to stop the converter.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| The window says **"ffmpeg is not installed"** | Redo **step 2, One-time setup**. |
| The browser page doesn't open | Open your browser yourself and go to **http://localhost:4747** |
| **"Something went wrong"** after clicking Convert | The file may not be an audio file, or may be damaged. Try another file. |
| Windows says **"python is not recognized"** | Restart your computer after setup, then try again. |
| Anything else | Take a screenshot of the Terminal or black window and send it over. |
