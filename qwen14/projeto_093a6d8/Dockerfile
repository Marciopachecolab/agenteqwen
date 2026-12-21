# Image of the project: the web interface (src.app) by default, or the MCP server.
#
#   docker build -t agregation-agent .
#   docker run -p 7860:7860 --env-file .env agregation-agent          -> http://localhost:7860
#   docker run -p 8000:8000 agregation-agent pixi run python -m src.mcp_server --http
#                                                                       -> http://localhost:8000/mcp
#
# The API keys and the Kaggle address are read from .env at run time (--env-file):
# they are never copied into the image.

FROM ghcr.io/prefix-dev/pixi:latest

WORKDIR /app

# the environment first: this layer is rebuilt only when the dependencies change
COPY pixi.toml pixi.lock ./
RUN pixi install --locked

# then the project
COPY src ./src
COPY configs ./configs
COPY data ./data
COPY runs ./runs

# listen on all interfaces, so that the ports can be reached from outside the container
ENV GRADIO_SERVER_NAME=0.0.0.0 \
    GRADIO_SERVER_PORT=7860 \
    GRADIO_ANALYTICS_ENABLED=False \
    MCP_HOST=0.0.0.0

EXPOSE 7860 8000

CMD ["pixi", "run", "python", "-m", "src.app"]
