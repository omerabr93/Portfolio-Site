from flask import Flask, render_template

from . import content


def create_app():
    app = Flask(__name__)

    @app.route("/")
    def index():
        return render_template(
            "index.html",
            site=content.SITE,
            skills=content.SKILLS,
            experience=content.EXPERIENCE,
            work=content.WORK,
            education=content.EDUCATION,
            focus_areas=content.FOCUS_AREAS,
        )

    return app


app = create_app()
