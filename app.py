from flask import Flask, render_template

app = Flask(__name__)

# Jewelry Collection - Sab kuch sahi sequence mein match kar diya gaya hai
jewelry_items = [
    {
        "name": "Emerald Diamond Necklace",
        "price": "$1,200",
        "image": "https://images.pexels.com/photos/1458867/pexels-photo-1458867.jpeg?auto=compress&cs=tinysrgb&w=800"
    },
    {
        "name": "Gold Wedding Rings",
        "price": "$850",
        "image": "https://images.pexels.com/photos/248077/pexels-photo-248077.jpeg?auto=compress&cs=tinysrgb&w=800"
    },
    {
        "name": "Blue Tassel Earrings",
        "price": "$450",
        "image": "https://images.pexels.com/photos/1413420/pexels-photo-1413420.jpeg?auto=compress&cs=tinysrgb&w=800"
    },
    {
        "name": "Silver Crystal Bangles",
        "price": "$950",
        "image": "https://images.pexels.com/photos/265906/pexels-photo-265906.jpeg?auto=compress&cs=tinysrgb&w=800"
    }
]

@app.route('/')
def home():
    # 'jewelry' variable index.html mein use ho raha hai
    return render_template('index.html', jewelry=jewelry_items)

if __name__ == '__main__':
    # Local chalane ke liye 0.0.0.0 aur port 5000 best hai
    app.run(host='0.0.0.0', port=5000, debug=True)