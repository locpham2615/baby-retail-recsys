from pyspark.sql import SparkSession


def create_spark_session(app_name: str = "BabyRetailSystem") -> SparkSession:
    spark = (
        SparkSession.builder
        .appName(app_name)
        .master("local[4]")           # dùng 4 cores thay vì tất cả, tránh tranh RAM

        # Memory 
        .config("spark.driver.memory",          "6g")   # 6GB cho Spark
        .config("spark.driver.maxResultSize",   "1g")   # giới hạn collect() về driver
        .config("spark.memory.fraction",        "0.7")
        .config("spark.memory.storageFraction", "0.3")

        #Shuffle: ít partition hơn = ít overhead hơn 
        .config("spark.sql.shuffle.partitions", "8")
        .config("spark.default.parallelism",    "8")

        # Parquet tối ưu
        .config("spark.sql.parquet.mergeSchema",     "false")
        .config("spark.sql.parquet.filterPushdown",  "true")
        .config("spark.sql.files.maxPartitionBytes", "128m")

        #Tắt Arrow (xung đột Java 17+ trên Fedora)
        .config("spark.sql.execution.arrow.pyspark.enabled", "false")

        # JVM flags cho Java 17+ 
        .config("spark.driver.extraJavaOptions",
                "--add-opens=java.base/sun.nio.ch=ALL-UNNAMED "
                "--add-opens=java.base/java.nio=ALL-UNNAMED "
                "--add-opens=java.base/java.lang=ALL-UNNAMED "
                "--add-opens=java.base/java.util=ALL-UNNAMED")

        # AQE 
        .config("spark.sql.adaptive.enabled",                      "true")
        .config("spark.sql.adaptive.coalescePartitions.enabled",   "true")
        .config("spark.sql.autoBroadcastJoinThreshold",            "50m")

        # Misc 
        .config("spark.ui.showConsoleProgress", "false")

        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")
    print(f"SparkSession '{app_name}' khởi động")
    print(f"Cores: {spark.sparkContext.defaultParallelism} | Memory: 6GB")
    return spark


def stop_spark(spark: SparkSession) -> None:
    spark.stop()
    print("SparkSession đã dừng")