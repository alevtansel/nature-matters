from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <title>Eco News Hub</title>
    <meta charset="utf-8">

    <style>
    body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #04140e;
    color: white;
}

    .page-wrapper {
    max-width: 1402px;
    margin: 0 auto;
    background: #071a12;
    min-height: 100vh;
}    
.navbar {
    background: #0b2418;
    padding: 18px 45px;
    display: flex;
    justify-content: space-between;
    align-items: center;
}

        .logo {
            font-size: 30px;
            font-weight: bold;
            color: #7ee787;
        }

        .nav a {
            color: white;
            text-decoration: none;
            margin-left: 22px;
            font-weight: bold;
        }

.hero {
   min-height: 320px; 
    
    background:
        linear-gradient(rgba(0,0,0,.35), rgba(0,25,12,.65)),
        url('/static/images/hero-flamingo.jpg');
    background-size: cover;
    background-position: left center;
    display: flex;
    justify-content: flex-end;
    align-items: center;
    padding: 30px 60px;
}

.hero-content {
    max-width: 480px;
    margin-left: auto;
    margin-right: 30px;
}

.hero h1 {
    font-size: 38px;
    margin: 0 0 20px;
    line-height: 1.1;
}

.hero p {
    font-size: 19px;
    line-height: 1.5;
    max-width: 480px;
}
    
          
        .btn {
            display: inline-block;
            background: #22c55e;
            color: white;
            padding: 15px 30px;
            border-radius: 30px;
            text-decoration: none;
            margin-right: 14px;
            font-weight: bold;
        }

        .btn-outline {
            background: transparent;
            border: 2px solid #22c55e;
        }

        .section {
            padding: 40px;
        }

        .section h2 {
            font-size: 34px;
            margin-bottom: 25px;
        }

        .news-grid {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 18px;
        }

        .cards {
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 24px;
        }

        .news-card, .card {
    background: #10291d;
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0 10px 25px rgba(0,0,0,.25);
    transition: all .3s ease;
}

.card:hover {
    transform: translateY(-4px);
}

        
        
        .news-image {
    width: 100%;
    height: 135px;
    object-fit: cover;
    border-radius: 12px;
    margin-bottom: 15px;
}

.news-card small {
    color: #8fb89a;
    display: block;
    margin-top: 12px;
}


        .news-card span {
            color: #7ee787;
            font-size: 13px;
            font-weight: bold;
        }

        .news-card h3,
        .card h3 {
            color: #7ee787;
        }

        .petition {
            margin: 40px 55px;
            background: linear-gradient(90deg, #123524, #1f7a3a);
            padding: 32px;
            border-radius: 22px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        footer {
            background: #06140e;
            padding: 40px;
            text-align: center;
            color: #aaa;
            margin-top: 40px;
        }

        @media(max-width:900px) {
            .navbar {
                flex-direction: column;
                gap: 15px;
            }

            .nav a {
                display: inline-block;
                margin: 8px;
            }

            .hero {
                padding: 35px;
                min-height: 430px;
            }

            .hero-content {
                margin-left: 0;
            }

            .hero h1 {
                font-size: 40px;
            }

            .news-grid,
            .cards {
                grid-template-columns: 1fr;
            }

            .petition {
                flex-direction: column;
                text-align: center;
                margin: 30px;
            }
        }
    </style>
</head>

<body>

<div class="page-wrapper">

    <div class="navbar">
        <div class="logo">🦩 Eco News Hub</div>

        <div class="nav">
            <a href="#">Home</a>
            <a href="#climate">Climate</a>
            <a href="#conservation">Conservation</a>
            <a href="#environment">Environment</a>
            <a href="#wildlife">Wildlife</a>
            <a href="#petitions">Petitions</a>
            <a href="#contact">Contact</a>
        </div>
    </div>

    <section class="hero">
        <div class="hero-content">
            <h1>Stay Informed. Save Our Planet.</h1>
            <p>Real-time climate, conservation, environment and wildlife news in one modern hub.</p>

            <a class="btn" href="#news">Explore News</a>
           
   <a class="btn btn-outline" href="#petitions">View Petitions 🍃</a>
        
        </div>
    </section>

    <section class="section" id="news">
        <h2>Latest Environmental News</h2>

        
        
        <div class="news-grid">

    <div class="news-card">
        <img src="/static/images/climate.jpg" class="news-image">
        <span>CLIMATE</span>
        <h3>Global temperatures continue to rise</h3>
        <p>Latest climate stories and sustainability updates from around the world.</p>
        <small>Reuters • June 2026</small>
    </div>

    <div class="news-card">
        <img src="/static/images/conservation.jpg" class="news-image">
        <span>CONSERVATION</span>
        <h3>Forests and wetlands need protection</h3>
        <p>Conservation groups are working to protect fragile ecosystems.</p>
        <small>Mongabay • June 2026</small>
    </div>

    <div class="news-card">
        <img src="/static/images/environment.jpg" class="news-image">
        <span>ENVIRONMENT</span>
        <h3>Clean energy projects are growing</h3>
        <p>Renewable energy investments are increasing across many countries.</p>
        <small>BBC Environment • June 2026</small>
    </div>

    <div class="news-card">
        <img src="/static/images/wildlife.jpg" class="news-image">
        <span>WILDLIFE</span>
        <h3>Wildlife protection efforts continue</h3>
        <p>New actions are being taken to protect animals and biodiversity.</p>
        <small>National Geographic • June 2026</small>
    </div>

</div>

                    
                    <div class="news-card">
                <span>CONSERVATION</span>
                <h3>Forests and wetlands need protection</h3>
                <p>Conservation groups are working to protect fragile ecosystems.</p>
            </div>

            <div class="news-card">
                <span>ENVIRONMENT</span>
                <h3>Clean energy projects are growing</h3>
                <p>Renewable energy investments are increasing across many countries.</p>
            </div>

            <div class="news-card">
                <span>WILDLIFE</span>
                <h3>Wildlife protection efforts continue</h3>
                <p>New actions are being taken to protect animals and biodiversity.</p>
            </div>
        </div>
    </section>

    <section class="section">
        <h2>Explore Categories</h2>

        <div class="card" id="climate">
    <h3>🌡️ Climate</h3>
    <p>Climate change, clean energy and global warming news.</p>
</div>
            

      <div class="card" id="environment">
    <h3>🍃 Environment</h3>
    <p>Green policies, pollution, sustainability and innovation.</p>
</div>      

            
            <div class="card" id="environment">
                <h3>Environment</h3>
                <p>Green policies, pollution, sustainability and innovation.</p>
            </div>

            <div class="card" id="wildlife">
                <h3>Wildlife</h3>
                <p>Animals, biodiversity and habitat protection stories.</p>
            </div>
        </div>
    </section>

    <section class="petition" id="petitions">
        <div>
            <h2>Make a Difference</h2>
            <p>Support environmental campaigns and help protect nature.</p>
        </div>

        <a class="btn" href="#">View Petitions</a>
    </section>

    <footer id="contact">
        <p>🦩 Eco News Hub</p>
        <p>Contact: info@econewshub.com</p>
        <p>Climate • Conservation • Environment • Wildlife • Petitions</p>
    </footer>
</div>

</body>
</html>
"""