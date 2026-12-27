import json
import shutil
from pathlib import Path

from src.spark import start_spark
from src.tasks import (load_dataset, filter_wines_by_quality,
                       compute_average_feature, quality_distribution,
                       compute_analysis_by_type, save_rdd_to_file)
from src.visualizations import save_charts


def main():
    sc, logger = start_spark(number_cores=2, memory_gb=1)
    try:
        red_wine_rdd = load_dataset(sc, "input/winequality-red.csv", "red")
        white_wine_rdd = load_dataset(sc, "input/winequality-white.csv", "white")
        data_rdd = red_wine_rdd.union(white_wine_rdd).cache()

        high_quality_rdd = filter_wines_by_quality(data_rdd, 7, "gte")
        low_quality_rdd = filter_wines_by_quality(data_rdd, 4, "lte")

        high_quality_avg_alcohol = compute_average_feature(high_quality_rdd, 10)
        low_quality_avg_alcohol = compute_average_feature(low_quality_rdd, 10)

        averages = {
            "high_quality_avg_alcohol": high_quality_avg_alcohol,
            "low_quality_avg_alcohol": low_quality_avg_alcohol,
        }
        logger.warn(json.dumps(averages))
        print(json.dumps(averages, indent=2))

        quality_dist = quality_distribution(data_rdd).sortByKey().cache()
        type_analysis = compute_analysis_by_type(data_rdd).sortByKey().cache()

        outpath = Path("output")
        if outpath.is_dir():
            shutil.rmtree(outpath)

        save_rdd_to_file(quality_dist, "output/quality_distribution")
        save_rdd_to_file(type_analysis, "output/type_analysis")

        save_charts(quality_dist.collect(), type_analysis.collect(),
                    high_quality_avg_alcohol, low_quality_avg_alcohol)
        print("Results saved to output/ and charts saved to img/.")
    finally:
        sc.stop()


if __name__ == "__main__":
    main()
