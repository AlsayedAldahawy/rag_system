from rest_framework.views import APIView
from rest_framework.response import Response
import os
from .utils.extract_text import extract_text
from .utils.extract_email_name import extract_email, extract_name
from .utils.evaluate_cv import evaluate_cv
from .utils.ranking import rank_candidates
from .utils.email_generator import generate_congrats_email
from django.views.generic import TemplateView


class EvaluateCVs(APIView):

    def post(self, request):
        job_title = request.data["job_title"]
        job_requirements = request.data["job_requirements"]
        files = request.FILES.getlist("cvs")

        print(job_title, job_requirements, files)

        results = []

        for f in files:
            file_path = f"uploads/{f.name}"
            print("fp:     ", file_path)
            os.makedirs("uploads", exist_ok=True)
            with open(file_path, "wb") as fp:
                for chunk in f.chunks():
                    fp.write(chunk)

            ext = os.path.splitext(file_path)[1].lower()
            full_text = extract_text(file_path, ext)
            print(full_text)

            email = extract_email(full_text)
            print(email)

            name = extract_name(full_text)
            print(name)

            evaluation = evaluate_cv(full_text, job_title, job_requirements)

            results.append(
                {
                    "name": name,
                    "email": email,
                    "score": evaluation["score"],
                    "strengths": evaluation["strengths"],
                    "missing": evaluation["missing"],
                    "summary": evaluation["summary"],
                    "full_text": full_text,
                }
            )

        ranking = rank_candidates(results)

        top = ranking[0]
        email_text = generate_congrats_email(top["name"], top["email"], job_title)

        print(email_text)

        return Response(
            {"candidates": results, "ranking": ranking, "winner_email_text": email_text}
        )


class CVIndexView(TemplateView):
    template_name = "cv_agent/index.html"
    content_type = "text/html"
