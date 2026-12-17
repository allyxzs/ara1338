.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1338 demo
grafico:
	./bin/ara1338 grafico assets/grafico.svg
serve:
	./bin/ara1338 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1338 grafico /tmp/ara1338-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1338-grafico-check.svg
	./bin/ara1338 demo > /dev/null
	./bin/ara1338 explore exemplo/poemas.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
