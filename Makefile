install:
	pip install -r requirements.txt

sample:
	python ingestion/generate_sample_bronze.py
	python transformations/run_pipeline.py

up:
	cd docker && docker compose up -d

down:
	cd docker && docker compose down

dashboard:
	streamlit run dashboard/app.py
