from flask import Flask, request, jsonify
from flask_cors import CORS
from transformers import BlipProcessor, BlipForConditionalGeneration
from PIL import Image
import torch

app = Flask(__name__)
CORS(app)

# Load BLIP model
processor = BlipProcessor.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

model = BlipForConditionalGeneration.from_pretrained(
    "Salesforce/blip-image-captioning-base"
)

@app.route('/generate-caption', methods=['POST'])
def generate_caption():
    if 'image' not in request.files:
        return jsonify({"error": "No image provided"}), 400

    image_file = request.files['image']
    style = request.form.get('style', 'descriptive')

    image = Image.open(image_file).convert('RGB')

    # Add text prefix based on style
    prefix = ""
    if style == 'poetic':
        prefix = "a beautiful and poetic scene of "
    elif style == 'technical':
        prefix = "a detailed and technical view showing "
    elif style == 'social':
        prefix = "a highly aesthetic social media photo of "
    else:
        prefix = "a photograph of "

    inputs = processor(image, text=prefix, return_tensors="pt")

    out = model.generate(**inputs, max_new_tokens=50)
    caption = processor.decode(out[0], skip_special_tokens=True)

    # Post-process for some styles since BLIP is relatively simple
    if style == 'social':
        caption = caption + " 🔥📸✨ #amazing #photooftheday"
    elif style == 'poetic':
        caption = caption + ", whispering tales of the unseen."

    # Extract some simple tags
    words = [w.strip(',.') for w in caption.split() if len(w) > 3 and not w.startswith('#') and w.isalpha()]
    tags = list(set(words))
    tags.append(style)

    return jsonify({
        "caption": caption.capitalize(),
        "tags": tags[:5]
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)