const API_BASE = "http://localhost:8000";

// ----------------------
// Upload Video
// ----------------------
document.getElementById("uploadForm").addEventListener("submit", async (e) => {
    e.preventDefault();

    const fileInput = document.getElementById("videoFile");
    const title = document.getElementById("title").value;
    const caption = document.getElementById("caption").value;

    const platforms = [];
    document.querySelectorAll(".platforms input:checked").forEach(chk => {
        platforms.push(chk.value);
    });

    if (platforms.length === 0) {
        alert("Please select at least one platform.");
        return;
    }

    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    // JSON body inside form-data (FastAPI supports this)
    formData.append("title", title);
    formData.append("caption", caption);
    formData.append("platforms", JSON.stringify(platforms));

    const response = await fetch(`${API_BASE}/upload`, {
        method: "POST",
        body: formData,
    });

    const data = await response.json();
    console.log("Upload Response:", data);

    alert("Uploaded! Processing started.");
    loadPosts();
});

// ----------------------
// Load Recent Posts
// ----------------------
async function loadPosts() {
    const postsDiv = document.getElementById("posts");
    postsDiv.innerHTML = "Loading posts...";

    const res = await fetch(`${API_BASE}/posts`);
    const posts = await res.json();

    postsDiv.innerHTML = "";

    posts.forEach(post => {
        const card = document.createElement("div");
        card.className = "post-card";
        card.innerHTML = `
            <strong>ID:</strong> ${post.id} <br>
            <strong>Title:</strong> ${post.title} <br>
            <strong>Status:</strong> ${post.status} <br>
            <strong>Platforms:</strong> ${post.platforms.join(", ")} <br>
            <strong>Result:</strong> <pre>${JSON.stringify(post.result, null, 2)}</pre>
        `;
        postsDiv.appendChild(card);
    });
}

// Load posts on page open
loadPosts();
