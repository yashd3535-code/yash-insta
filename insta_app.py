from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """

<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>My Reels App</title>

<style>

*{
margin:0;
padding:0;
box-sizing:border-box;
font-family:Arial;
}

body{
background:black;
overflow:hidden;
color:white;
}

.reel-container{
height:100vh;
width:100%;
position:relative;
}

video{
width:100%;
height:100vh;
object-fit:cover;
}

.logo{
position:absolute;
top:20px;
left:20px;
font-size:28px;
font-weight:bold;
z-index:10;
}

.user-info{
position:absolute;
bottom:100px;
left:20px;
z-index:10;
}

.user-info h2{
font-size:20px;
margin-bottom:5px;
}

.bottom-menu{
position:fixed;
bottom:0;
width:100%;
height:75px;
background:#111;
display:flex;
justify-content:space-around;
align-items:center;
border-top:1px solid #333;
}

.menu-item{
color:white;
text-align:center;
cursor:pointer;
transition:0.3s;
}

.menu-item:hover{
color:red;
transform:scale(1.1);
}

.icon{
display:block;
font-size:16px;
margin-bottom:4px;
}

</style>
</head>

<body>

<div class="reel-container">

<div class="logo">
MY REELS
</div>

<video autoplay muted loop controls>
<source src="https://www.w3schools.com/html/mov_bbb.mp4" type="video/mp4">
</video>

<div class="user-info">
<h2>@yash_creator</h2>
<p>Simple reel app made with Python</p>
</div>

</div>

<div class="bottom-menu">

<div class="menu-item">
<span class="icon">HOME</span>
</div>

<div class="menu-item">
<span class="icon">REELS</span>
</div>

<div class="menu-item">
<span class="icon">CHAT</span>
</div>

<div class="menu-item">
<span class="icon">ACCOUNT</span>
</div>

</div>

</body>
</html>

"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run(debug=True)
