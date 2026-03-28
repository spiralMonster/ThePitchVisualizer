# 🎬 The Pitch Visualizer

**The Pitch Visualizer** is a multi-agent AI system that transforms narrative text into a **multi-panel visual storyboard**. It intelligently decomposes text into meaningful segments and generates high-quality images using multiple open-source models, selecting the best outputs through an evaluation pipeline.

---

## 🚀 Overview

The goal of this project is to bridge the gap between **textual storytelling and visual representation**.

Given a block of narrative text, the system:
1. Breaks it into key moments (segments)
2. Converts each segment into a detailed image prompt
3. Generates images using multiple models
4. Evaluates and selects the best image for each segment

---

## 🧠 System Architecture

The system is built using a **multi-agent approach**, consisting of:

- **VisualCreatingAgent**
- **EvaluationAgent**

---

## 🎨 VisualCreatingAgent

This agent is responsible for transforming text into visuals.

### Workflow:

1. **Input Processing**
   - Takes narrative text from the user

2. **Segmentation**
   - Uses an LLM to divide the text into meaningful segments (story beats)

3. **Prompt Generation**
   - Converts each segment into a **rich, descriptive prompt**
   - Incorporates:
     - Style preferences (e.g., cinematic, Pixar, cyberpunk)
     - Visual techniques (brightness, contrast, composition, cues)

4. **Image Generation**
   - Sends prompts to multiple open-source models:
     - Stable Diffusion
     - FLUX
     - GLM

5. **Output**
   - Produces multiple candidate images for each segment

---

## 🧪 EvaluationAgent

This agent evaluates and selects the best image among candidates.

### Evaluation Criteria:

1. **Text-Image Similarity**
   - Uses **OpenCLIP embeddings** to measure how well the generated image matches the prompt

2. **Consistency Check**
   - Compares current images with previously generated images to ensure visual coherence across storyboard panels

3. **Scoring System**
   - Assigns scores to each generated image based on the above metrics

4. **Image Selection**
   - Chooses the best image using the evaluation scores

---

## ⚖️ Why Multiple Models?

Using multiple image generation models helps:
- Reduce model-specific bias
- Improve diversity in outputs
- Increase the likelihood of high-quality results

---

## 🧩 Tech Stack

- **LLMs** for segmentation & prompt generation
- **Stable Diffusion**, **FLUX**, **GLM** for image generation
- **OpenCLIP** for embedding-based evaluation
- Python (LangChain / LangGraph based workflow)

---

## 🏗️ Architecture Diagrams

### VisualCreatingAgent Architecture
![VisualCreatingAgent Architecture](assets/visual_creating_agent_graph.png)

### EvaluationAgent Architecture
![EvaluationAgent Architecture](assets/evaluating_agent_graph.png)


---

## 🖼️ The Pitch Visualizer UI 

Below are some screenshots of 'The Pitch Visualizer' interface: 

![](assets/ui1.png)
![](assets/ui2.png)
![](assets/ui3.png)
![](assets/ui4.png)
---

## 📌 Features

- Multi-agent modular design
- Intelligent prompt engineering
- Multi-model image generation
- Automated evaluation and selection
- Style-controlled visual outputs
- Consistent storyboard generation

---



## 🚀 How to Run

1. Clone the repository
   ```bash
   git clone https://github.com/spiralMonster/ThePitchVisualizer
   cd ThePitchVisualizer

2. Install dependencies
   ```bash
   pip install -r requirements.txt

3. Create a `.env` file and set the required variables
   ```bash
   HF_TOKEN=
   OPENAI_API_KEY=
   MISTRAL_API_KEY=
   GROQ_API_KEY=
   COHERE_API_KEY

4. Run the streamlit app
   ```bash
   export PYTHONPATH=$(pwd)
   cd src
   streamlit run main.py