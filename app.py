from flask import Flask, request, jsonify
from flask_cors import CORS
import pymysql

app = Flask(__name__)

CORS(app)

db = pymysql.connect(
    host='localhost',
    user='root',
    password='Anusha@21',
    database='blogdb'
)

cursor = db.cursor()

# Home Route
@app.route('/')
def home():

    return jsonify({
        "message":"Blog Backend Running Successfully"
    })

# Register User
@app.route('/register', methods=['POST'])
def register():

    data = request.json

    username = data['username']
    password = data['password']

    sql = "INSERT INTO users(username,password) VALUES(%s,%s)"

    cursor.execute(sql,(username,password))

    db.commit()

    return jsonify({
        "message":"User Registered"
    })

# Login
@app.route('/login', methods=['POST'])
def login():

    data = request.json

    username = data['username']
    password = data['password']

    sql = "SELECT * FROM users WHERE username=%s AND password=%s"

    cursor.execute(sql,(username,password))

    user = cursor.fetchone()

    if user:

        return jsonify({
            "message":"Login Success"
        })

    else:

        return jsonify({
            "message":"Invalid Credentials"
        })

# Add Post
@app.route('/add_post', methods=['POST'])
def add_post():

    data = request.json

    title = data['title']
    content = data['content']

    sql = "INSERT INTO posts(title,content) VALUES(%s,%s)"

    cursor.execute(sql,(title,content))

    db.commit()

    return jsonify({
        "message":"Post Added"
    })

# Get Posts
@app.route('/posts', methods=['GET'])
def posts():

    cursor.execute("SELECT * FROM posts")

    posts = cursor.fetchall()

    output = []

    for post in posts:

        output.append({
            "id":post[0],
            "title":post[1],
            "content":post[2]
        })

    return jsonify(output)

# Delete Post
@app.route('/delete_post/<int:id>', methods=['DELETE'])
def delete_post(id):

    sql = "DELETE FROM posts WHERE id=%s"

    cursor.execute(sql,(id))

    db.commit()

    return jsonify({
        "message":"Post Deleted"
    })

# Edit Post
@app.route('/edit_post/<int:id>', methods=['PUT'])
def edit_post(id):

    data = request.json

    title = data['title']
    content = data['content']

    sql = "UPDATE posts SET title=%s, content=%s WHERE id=%s"

    cursor.execute(sql,(title,content,id))

    db.commit()

    return jsonify({
        "message":"Post Updated"
    })

# Add Comment
@app.route('/add_comment', methods=['POST'])
def add_comment():

    data = request.json

    post_id = data['post_id']
    comment = data['comment']

    sql = "INSERT INTO comments(post_id,comment) VALUES(%s,%s)"

    cursor.execute(sql,(post_id,comment))

    db.commit()

    return jsonify({
        "message":"Comment Added"
    })

if __name__ == '__main__':
    app.run(debug=True)