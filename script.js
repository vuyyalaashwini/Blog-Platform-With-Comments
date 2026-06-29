fetchPosts();

function addPost(){

    let title =
    document.getElementById("title").value;

    let content =
    document.getElementById("content").value;

    fetch("http://127.0.0.1:5000/add_post",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            title:title,
            content:content
        })

    })

    .then(response => response.json())

    .then(data => {

        alert(data.message);

        fetchPosts();

    });

}

function fetchPosts(){

    fetch("http://127.0.0.1:5000/posts")

    .then(response => response.json())

    .then(data => {

        let output = "";

        data.forEach(post => {

            output += `
            
            <div class="post">

                <h2>${post.title}</h2>

                <p>${post.content}</p>

                <input
                    type="text"
                    id="comment${post.id}"
                    placeholder="Write Comment"
                >

                <button onclick="addComment(${post.id})">
                    Add Comment
                </button>

            </div>

            `;

        });

        document.getElementById("posts").innerHTML = output;

    });

}

function addComment(postId){

    let comment =
    document.getElementById("comment"+postId).value;

    fetch("http://127.0.0.1:5000/add_comment",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            post_id:postId,
            comment:comment
        })

    })

    .then(response => response.json())

    .then(data => {

        alert(data.message);

    });

}
function logout(){

    alert("Logout Successful");

    window.location.href = "login.html";

}