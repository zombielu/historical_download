.PHONY: lint test build_image

hint:
	echo "make [label]\n\n" \
		"  Manually check code style / run test cases / deploy the code.\n\n" \
		"labels:\n\n" \
		"\t* lint\t\t\t- check code style\n" \
		"\t* test\t\t\t- run test cases\n"

lint:
	pipenv run flake8 historical_download/* tests/*

test:
	pipenv run pytest tests

build_image:
	docker build -t zeeon/historical_download .
