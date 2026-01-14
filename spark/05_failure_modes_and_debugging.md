# Module 5: Failure Modes & Debugging
**Concept**: When Reality Hits

In production, Spark rarely fails because of "logic". It fails because of **Physics** (Memory, Network, Disk).

## 1. The Out of Memory (OOM) Zoo

### A. Driver OOM (`java.lang.OutOfMemoryError`)
- **Symptoms**: App crashes immediately or hangs.
- **Cause**:
    - `collect()`ing a huge DataFrame to the driver.
    - Huge Broadcast variable (table > driver heap).
- **Fix**: Don't `collect()`. Increase `spark.driver.memory`.

### B. Executor OOM
- **Symptoms**: "Lost Task", "Container killed by YARN for exceeding memory limits".
- **Cause**:
    - **High Concurrency**: Too many cores per executor (memory shared by too many threads).
    - **Big Partition**: One partition is 5GB, but execution memory is 2GB.
- **Fix**: Reduce cores per executor, increase memory, or increase partitions (reduce partition size).

---

## 2. Data Skew: The Sentinel Performance Killer
**Definition**: Data is not evenly distributed. 1 partition has 1 million records; 99 partitions have 10 records.

**Symptoms**:
- The "Tail Problem": 999 tasks finish in 1 minute. 1 task takes 1 hour.
- Executor OOM on just *one* executor.

**Solutions**:
1.  **Salted Keys**: Add a random suffix to the join key to force redistribution.
    - Key "A" -> "A_1", "A_2"...
2.  **Broadcast Join**: If the skewed table is joined with a small table, forcing a Broadcast Join completely avoids the shuffle/skew problem.
3.  **Adaptive Query Execution (AQE)**: Spark 3.x can automatically detect skew and split the big partition into smaller tasks.

---

## 3. The "Slow Stage" Checklist
If a stage is slow, check:
1.  **Skew**: Look at the "Max" vs "Median" task duration in the Spark UI.
2.  **Spill**: Check "Disk Spill" metric. If memory is full, Spark writes to disk (slow).
    - Fix: Increase memory or partitions.
3.  **UDFs**: Python UDFs are black boxes and often slow. Use PandasUDFs or native SQL functions.

---

## 4. Active Recall

🛑 **STOP & RECALL**

**Q1: Why does `count()` sometimes trigger an OOM if the data is just being counted?**
<details>
<summary>Answer</summary>
Trick question. `count()` usually *doesn't* trigger OOM because it's a narrow transformation/aggregation. However, if the underlying read involves parsing a malformed heavy CSV/XML where a single row is massive (bigger than memory), it can OOM.
</details>

**Q2: AQE (Adaptive Query Execution) is on. Do I still need to worry about skew?**
<details>
<summary>Answer</summary>
Yes. AQE helps split *read* or *shuffle* partitions, but if the logic itself creates an explosion of data (e.g., `explode()` on a massive array) *within* a task, AQE often kicks in too late or can't help the intra-task memory pressure fully. Salting is still a valid senior pattern.
</details>
