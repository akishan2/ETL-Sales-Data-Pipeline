from etl.logger import setup_logger

from etl.extract import extract_sales_data
from etl.transform import transform_sales_data
from etl.validate import validate_sales_data
from etl.load import load_sales_data

from reports.sales_analysis import run_sales_analysis
from reports.visualize_sales import visualize_sales


logger = setup_logger()


def run_pipeline():
    logger.info("ETL SALES PIPELINE STARTED")

    try:
        logger.info("STEP 1: EXTRACT")
        raw_data = extract_sales_data()

        logger.info("STEP 2: TRANSFORM")
        clean_data = transform_sales_data(raw_data)

        logger.info("STEP 3: VALIDATE")
        validate_sales_data(clean_data)

        logger.info("STEP 4: LOAD")
        load_sales_data(clean_data)

        logger.info("STEP 5: SQL ANALYSIS")
        run_sales_analysis()

        logger.info("STEP 6: VISUALIZATION")
        visualize_sales()

        logger.info("ETL PIPELINE COMPLETED SUCCESSFULLY")

    except Exception:
        logger.exception("ETL PIPELINE FAILED")
        raise


if __name__ == "__main__":
    run_pipeline()