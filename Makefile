.PHONY: help install run clean setup sync

help:
	@echo "APVC - Another PDF to Video Converter"
	@echo ""
	@echo "Available commands:"
	@echo ""
	@echo "  make setup    - Initialize uv project and install dependencies"
	@echo "  make sync     - Sync dependencies with requirements.txt"
	@echo "  make install  - Install Python dependencies"
	@echo "  make run      - Start the Flask application"
	@echo "  make clean    - Remove temporary files and outputs"
	@echo "  make deps     - Show system dependencies installation commands"
	@echo ""

setup:
	uv venv
	uv pip install -r requirements.txt
	@echo ""
	@echo "Setup complete! Use 'make run' or activate with: source .venv/bin/activate"

sync:
	uv pip sync requirements.txt

install:
	uv pip install -r requirements.txt

run:
	uv run python app.py

clean:
	rm -rf static/uploads/*
	rm -rf output/*
	rm -rf temp/*
	rm -rf __pycache__
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	@echo "Cleanup complete"

deps:
	@echo "System dependencies required:"
	@echo ""
	@echo "Ubuntu/Debian:"
	@echo "  sudo apt-get install ffmpeg poppler-utils"
	@echo ""
	@echo "macOS:"
	@echo "  brew install ffmpeg poppler"
	@echo ""
