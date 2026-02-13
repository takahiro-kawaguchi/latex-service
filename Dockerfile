FROM texlive/texlive:latest


RUN curl -LsSf https://astral.sh/uv/install.sh | sh

# Ensure the installed binary is on the `PATH`
ENV PATH="/root/.local/bin/:$PATH"

COPY app /app
WORKDIR /app
RUN uv sync
CMD ["uv", "run", "main.py"]