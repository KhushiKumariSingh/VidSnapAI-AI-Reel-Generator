# 🎬 VidSnapAI

**VidSnapAI** is an AI-powered reel generation web application that automates short-form video creation using AI-generated voiceovers, media processing, and video editing workflows. The platform enables users to upload media, generate AI voiceovers using the ElevenLabs API, and create engaging short-form content through a simple and user-friendly interface.

---

# 🚀 Features

* AI-powered reel and short-video generation
* Media upload and management system
* AI voice generation using ElevenLabs API
* Automated video processing workflow
* User-friendly and responsive interface
* Audio and media integration for enhanced content creation

---

# 🛠 Tech Stack

## Frontend

* HTML
* CSS
* Bootstrap
* JavaScript

## Backend

* Python
* Flask

## Libraries & APIs

* ElevenLabs API (Text-to-Speech / Voice Generation)
* FFmpeg (Video Processing)
* Python Media Processing Utilities

---

# 📂 Project Structure

```bash
VidSnapAI/
│── .vscode/                 # VS Code settings
│── __pycache__/             # Python cache files
│── sample_images/           # Sample media/images
│── static/                  # Static assets (CSS, JS, Images)
│── templates/               # HTML templates
│── user_uploads/            # Uploaded user files
│── config.py                # Project configuration
│── generate_process.py      # Reel/video generation logic
│── text_to_audio.py         # ElevenLabs text-to-audio processing
│── main.py                  # Main application entry point
│── test.py                  # Testing scripts
│── ffmpeg_command.txt       # FFmpeg commands reference
│── sample_input_ffmpeg.txt  # Sample FFmpeg input
│── done.txt                 # Process/output tracking
│── README.md                # Project documentation
```

---

# ⚙️ Installation & Setup

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/VidSnapAI.git
```

## 2️⃣ Navigate to the Project Directory

```bash
cd VidSnapAI
```

## 3️⃣ Create a Virtual Environment

```bash
python -m venv venv
```

## 4️⃣ Activate the Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Mac/Linux

```bash
source venv/bin/activate
```

## 5️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

## 6️⃣ Configure API Key

Create a `.env` file or update your configuration with:

```env
ELEVENLABS_API_KEY=your_api_key_here
```

## 7️⃣ Run the Application

```bash
python main.py
```

---

# 🎯 How It Works

1. Upload media files
2. Generate AI voice/audio using ElevenLabs
3. Process media using FFmpeg workflows
4. Generate and export short-form video/reel outputs

---

# 🔮 Future Improvements

* Advanced AI editing capabilities
* Improved reel customization options
* Additional AI voice selections
* Enhanced UI/UX design
* Faster media processing pipeline

---

# 🤝 Contributing

Contributions, improvements, and suggestions are welcome.

### Steps to Contribute

1. Fork the repository
2. Create a new branch
3. Commit your changes
4. Submit a pull request

---

# 👩‍💻 Author

**Khushi Kumari Singh**

Built as an AI-powered media automation and reel generation project.
