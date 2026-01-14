# Module 6: Real World Patterns & Mental Models
**Concept**: Architecting for Reality

## 1. Pattern: The "Double Read" Anti-Pattern
**Scenario**:
```python
df = spark.read.parquet(...)
df_filtered = df.filter(...)
print(df_filtered.count()) # Action 1
df_filtered.write.save(...) # Action 2
```
**Consequence**: Spark re-computes the entire lineage *twice*. It reads the parquet, filters, and counts. Then it reads the parquet **again**, filters, and writes.
**Fix**: `df_filtered.cache()` (if it fits in memory) or Checkpoint.

---

## 2. Pattern: Salting for Skew (The Code)
When joining a skewed Big Table (SkewCol) with a Small Table.

```python
# 1. Add random salt (0-9) to skewed key
big_df = big_df.withColumn("salt", (rand() * 10).cast("int"))

# 2. Replicate the small table 10 times
small_df = small_df.crossJoin(spark.range(10).toDF("salt"))

# 3. Join on Key AND Salt
joined = big_df.join(small_df, ["join_key", "salt"])
```
**Why**: This spreads the "heavy key" across 10 partitions instead of 1.

---

## 3. Pattern: Avoiding The "Small File" Problem
Writing 10,000 partitions results in 10,000 files. S3/HDFS hates this.
**Solution**:
1.  `df.coalesce(N).write...` (Safe, fast, but can't filter parallelism *upstream*).
2.  `df.repartition(N, "date").write...` (Ensures uniform file sizes per directory).

---

## 4. Parting Thoughts: The Senior Mindset

1.  **Trust No One**: Not even the Catalyst Optimizer. Verify the Physical Plan.
2.  **Memory is Finite**: Always assume your data is bigger than your RAM.
3.  **Skew is the Norm**: Real data is rarely uniform.
4.  **Serialization is Expensive**: Keep data in Tungsten/Binary format as long as possible.

**Congratulations.** You now possess the mental model of the engine. Go build something massive.

---

## 5. Final Exercise
Go to your `spark/` folder.
Run a trivial job. Open the **Spark UI (port 4040)**.
Look at the **Environment** tab. Search for `spark.executor.memory`.
Look at the **SQL** tab. Click a query.
Find the blue boxes. Are you seeing `SortMergeJoin`?
If you can map every one of those blue boxes to a physical concept we discussed, you are ready.
