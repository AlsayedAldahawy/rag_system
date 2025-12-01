from openai import OpenAI

client = OpenAI()


def generate_congrats_email(name, email, job_title):
    prompt = f"""
    Write a professional congratulatory email inviting {name if name else 'the candidate'} 
    to the next interview step for the job title "{job_title}" at Aldahawy Systems.

    Address them formally.

    Include the following sender details:
    - Name: Alsayed Aldahawy
    - Job Title: Recruiter Head
    - Company: Aldahawy Systems
    - Phone: +20 1154854745
    - Email: alsayed@aldahawy.com

    The email should:
    - Replace placeholders like [Candidate's Name] with the actual name if available, otherwise use "candidate".
    - Mention the company name explicitly as Aldahawy Systems.
    - Be clear, professional, and concise.
    - Include suggested interview time slots (you can invent generic ones if needed).
    """

    res = client.chat.completions.create(
        model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content
