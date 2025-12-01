from django.shortcuts import render
from django.views.generic import TemplateView

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
import pdfplumber


class IndexView(TemplateView):
    template_name = "index.html"
    content_type = "text/html"


class UploadPDF(APIView):
    parser_classes = [MultiPartParser]

    def post(self, request):
        file = request.FILES["file"]
        text = ""

        # 1) Extract text
        with pdfplumber.open(file) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

            print(text)

        # 2) Chunk
        from .utils import chunk_text

        chunks = chunk_text(text)

        print(chunks)

        # 3) Store in Chroma
        from .vector_store import add_chunks_to_db

        add_chunks_to_db(chunks)

        return Response({"message": "PDF processed", "chunks_count": len(chunks)})


class AskQuestion(APIView):
    def post(self, request):
        question = request.data["question"]

        from .vector_store import vector_db

        # Retrieve top 3 relevant chunks
        results = vector_db.similarity_search(question, k=3)

        retrieved_text = "\n\n".join([r.page_content for r in results])

        # Now send to LLM
        from openai import OpenAI

        client = OpenAI()

        prompt = f"""
        Answer the question using ONLY the following text:

        {retrieved_text}

        Question: {question}
        """

        completion = client.chat.completions.create(
            model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}]
        )

        answer = completion.choices[0].message.content

        return Response({"answer": answer, "retrieved": retrieved_text})
