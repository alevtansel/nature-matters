from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from news_engine import get_news

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")


def fallback_news(category_name):
    return [{
        "title": f"No {category_name} news found",
        "summary": "Please check RSS source.",
        "link": "#",
        "published": ""
    }]

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    climate_news = get_news("climate") or fallback_news("climate")
    conservation_news = get_news("conservation") or fallback_news("conservation")
    environment_news = get_news("environment") or fallback_news("environment")
    wildlife_news = get_news("wildlife") or fallback_news("wildlife")

    news_cards = {
        "climate": climate_news[0],
        "conservation": conservation_news[0],
        "environment": environment_news[0],
        "wildlife": wildlife_news[0]
    }

    news_groups = {
        "climate": climate_news[:4],
        "conservation": conservation_news[:4],
        "environment": environment_news[:4],
        "wildlife": wildlife_news[:4]
    }

    return templates.TemplateResponse(
        request=request,
        name="home.html",
        context={
            "request": request,
            "news_cards": news_cards,
            "news_groups": news_groups
        }
    )

@app.get("/test-news")
def test_news():
    return {
        "climate": get_news("climate"),
        "conservation": get_news("conservation"),
        "environment": get_news("environment"),
        "wildlife": get_news("wildlife")
    }

@app.get("/privacy", response_class=HTMLResponse)
def privacy(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="privacy.html",
        context={
            "request": request
        }
    )

@app.get("/terms", response_class=HTMLResponse)
def terms(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="terms.html",
        context={
            "request": request
        }
    )

@app.get("/licenses", response_class=HTMLResponse)
def licenses(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="licenses.html",
        context={
            "request": request
        }
    )


@app.get("/debug-home", response_class=HTMLResponse)
def debug_home():
    return """
    <h1>Eco News Hub Debug</h1>
    <p>Main.py çalışıyor.</p>
    """


@app.get("/climate", response_class=HTMLResponse)
def climate_page(request: Request):
    climate_news = get_news("climate", 20)

    return templates.TemplateResponse(
        request=request,
        name="climate.html",
        context={
            "request": request,
            "climate_news": climate_news
        }
    )


@app.get("/conservation", response_class=HTMLResponse)
def conservation_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="conservation.html",
        context={}
    )


@app.get("/environment", response_class=HTMLResponse)
def environment_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="environment.html",
        context={}
    )


@app.get("/wildlife", response_class=HTMLResponse)
def wildlife_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="wildlife.html",
        context={}
    )


@app.get("/admin", response_class=HTMLResponse)
def admin_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="admin.html",
        context={}
    )

@app.get("/contact", response_class=HTMLResponse)
def contact_page(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="contact.html",
        context={"request": request}
    )
