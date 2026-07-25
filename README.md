# Kindoom

<p align="center">
  <img src="assets/photo.png" alt="Kindoom in Kindle" width="500">
</p>

Kindoom is a small project that brings your desktop to Amazon Kindle devices, making it possible to view your PC screen—and even stream Doom—on an e-ink display.

Kindoom starts a lightweight web server on your local network that streams your desktop to any device with a web browser capable of running basic JavaScript. Simply open the server address from your Kindle (or any compatible device) to start viewing the stream.

The project is designed specifically for e-ink displays, so the stream intentionally runs at a low frame rate (approximately **2 FPS**) to provide better compatibility and a more stable viewing experience.

As an additional feature, Kindoom can automatically launch and stream **Doom**, provided that **Crispy Doom** and a compatible **Doom** or **Freedoom** WAD are installed on your system.

## Installation

Clone the repository:

```bash
git clone https://github.com/dcdevcode/kindoom
cd kindoom
```

Run Kindoom:

```bash
uv run main.py
```

The application will start a local web server and display the URL you need to open from your Kindle or any other compatible device connected to the same local network.

## Requirements

### General

- uv

### To stream Doom

- Crispy Doom
- Doom WAD or Freedoom WAD

## Contributing

Contributions, bug reports, and feature requests are welcome.

If you find a bug, have an idea for an improvement, or would like to add a new feature, feel free to open an issue or submit a pull request.

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.