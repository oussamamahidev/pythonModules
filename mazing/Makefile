PYTHON = python3
MAIN = a_maze_ing.py

run:
	$(PYTHON) $(MAIN) config.txt

install:
	$(PYTHON) -m pip install -r requirements.txt

debug:
	$(PYTHON) -m pdb $(MAIN) config.txt

clean:
	find . -type d -name "__pycache__" -exec rm -r {} +
	find . -type d -name "dist" -exec rm -r {} +
	find . -type d -name ".mypy_cache" -exec rm -r {} +
	find . -type f -name "*.pyc" -delete
	rm -rf build *.egg-info

lint:
	@flake8 . && mypy . --warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

.PHONY: run install debug clean lint
