<p align="center"><img src="docs/banner.svg" alt="Build Small Hackathon 2026" width="100%"></p>

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio"> <img src="https://img.shields.io/badge/Modal-1B1B1B?style=for-the-badge" alt="Modal"> <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face"></p>

My apps for the Build Small Hackathon (Hugging Face × Gradio, June 2026), built around small open models.

| App | What it does | Code |
|---|---|---|
| [**StoryCode**](#storycode) | Upload a codebase and get its story in plain language, a map of how the files connect, and what is safe to edit. | [`storycode/`](storycode/) |
| [**TinyWorld**](#tinyworld) | Type an event and watch a neighbourhood of AI characters react, in their own voices. | [`tinyworld/`](tinyworld/) |
| [**DreamVoice**](#dreamvoice) | Bedtime stories told in a parent's own voice, in English or Kannada. | [`dreamvoice/`](dreamvoice/) |
| [**Bonsai**](#bonsai) | Photograph a receipt, see where the money went, and split items between people. | [`bonsai/`](bonsai/) |

The fifth entry, [DoodleBook](https://github.com/Sushruths04/Doodle-book), turns a drawing into a narrated storybook and keeps its own repository.

## StoryCode

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio"> <img src="https://img.shields.io/badge/Modal-1B1B1B?style=for-the-badge" alt="Modal"></p>

Upload a codebase and get its story in plain language, a map of how the files connect, and what is safe to edit.

<p align="center"><img src="docs/img/storycode.png" width="85%" alt="StoryCode"><br><sub>Start screen, run locally</sub></p>

**How it works:** Static analysis finds the facts first; MiniCPM4.1-8B only explains them.

[Code and setup](storycode/README.md) · [Original repository with full history](https://github.com/Sushruths04/vibecode-storyboard)

## TinyWorld

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio"> <img src="https://img.shields.io/badge/Modal-1B1B1B?style=for-the-badge" alt="Modal"> <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face"></p>

Type an event and watch a neighbourhood of AI characters react, in their own voices.

<p align="center"><img src="docs/img/tinyworld.png" width="85%" alt="TinyWorld"><br><sub>Demo page</sub></p>

**How it works:** Each character has a mood, a short memory and relationships.

[Code and setup](tinyworld/README.md) · [Original repository with full history](https://github.com/Sushruths04/tinyworld-reactive-neighborhood)

## DreamVoice

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio"> <img src="https://img.shields.io/badge/Hugging%20Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black" alt="Hugging Face"></p>

Bedtime stories told in a parent's own voice, in English or Kannada.

**How it works:** A small model writes the story; VoxCPM2 or IndicF5 reads it in the cloned voice.

[Code and setup](dreamvoice/README.md) · [Original repository with full history](https://github.com/Sushruths04/moonlit-voice)

## Bonsai

<p align="center"><img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"> <img src="https://img.shields.io/badge/Gradio-F97316?style=for-the-badge&logo=gradio&logoColor=white" alt="Gradio"> <img src="https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite"> <img src="https://img.shields.io/badge/Modal-1B1B1B?style=for-the-badge" alt="Modal"></p>

Photograph a receipt, see where the money went, and split items between people.

<p align="center"><img src="docs/img/bonsai.png" width="85%" alt="Bonsai"><br><sub>Start screen, run locally</sub></p>

**How it works:** MiniCPM-V reads each item; Open Food Facts gives the category.

[Code and setup](bonsai/README.md) · [Original repository with full history](https://github.com/Sushruths04/bonsai)
