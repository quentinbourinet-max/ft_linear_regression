UV_INSTALL_URL	= https://docs.astral.sh/uv/getting-started/installation/

all: install

check_uv:
	@command -v uv > /dev/null || { echo "uv is not installed:" \
		"$(UV_INSTALL_URL)"; exit 1; }

install: check_uv
	uv sync --locked

train: check_uv
	uv run --locked train.py

predict: check_uv
	uv run --locked predict.py

visualize: check_uv
	uv run --locked visualize.py

precision: check_uv
	uv run --locked precision.py

clean:
	rm -f thetas.json
	rm -f plot.png
	rm -rf __pycache__

fclean: clean
	rm -rf .venv

re: fclean all

.PHONY: all check_uv install train predict visualize precision clean fclean re
