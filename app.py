from flask import Flask, render_template

app = Flask(__name__)

# Glasses ka data (Products list)
glasses_collection = [
    {"id": 1, "name": "Classic Aviator", "price": "Rs. 2500", "image": "https://images.unsplash.com/photo-1572635196237-14b3f281503f?q=80&w=500&auto=format&fit=crop"},
    {"id": 2, "name": "Retro Wayfarer", "price": "Rs. 1800", "image": "https://images.unsplash.com/photo-1511499767390-a73359580ca4?q=80&w=500&auto=format&fit=crop"},
    {"id": 3, "name": "Round Blue-Cut", "price": "Rs. 3000", "image": "https://images.unsplash.com/photo-1577803645773-f9337f846d9f?q=80&w=500&auto=format&fit=crop"}
]

@app.route('/')
def home():
    return render_template('index.html', products=glasses_collection)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)