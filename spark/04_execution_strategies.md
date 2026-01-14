# Module 4: Execution Strategies (Shuffles & Joins)
**Concept**: How Data Moves

## 1. The Shuffle (The Root of All Evil)
A **Shuffle** occurs when data needs to be redistributed across the cluster.
- **Cause**: `groupBy`, `join`, `repartition`.
- **Mechanism**:
    1.  **Map Side (Write)**: Executors write data to local disk, bucketed by "Target Partition".
    2.  **Network**: Target executors pull their required blocks from Source executors.
    3.  **Reduce Side (Read)**: Target executors read and merge the files.

**Why is it slow?**
- Disk Writes (IO) + Network Transfer (Bandwidth) + Serialization (CPU).
- It breaks the "pipeline".

---

## 2. Join Strategies: The Big 3

Spark chooses a join strategy based on table size.

### A. Broadcast Hash Join (The "Fast" One)
- **Scenario**: One table is small (default < 10MB), one is big.
- **Mechanism**:
    1.  Driver collects the small table.
    2.  Driver broadcasts (copies) it to EVERY Executor.
    3.  Executors join local part of Big Table with the full copy of Small Table.
- **Cost**: ZERO Shuffle.
- **Risk**: OOM on Driver or Executor if "Small" table is actually huge.

### B. Sort Merge Join (The "Standard" One)
- **Scenario**: Both tables are huge.
- **Mechanism**:
    1.  **Shuffle**: Both tables are hashed on the Join Key and sent to the same partitions.
    2.  **Sort**: Both sides are sorted by the Join Key.
    3.  **Merge**: Iterate through both sorted lists to find matches.
- **Cost**: Heavy Shuffle + Sort.
- **Pros**: Can handle petabytes of data (spills to disk if memory is full).

### C. Shuffle Hash Join (The "Rare" One)
- **Scenario**: Both large, but one is smaller and fits in memory (but > Broadcast limit).
- **Mechanism**: Shuffle both, build a Hash Map of the smaller one on the executor, stream the larger one.
- **Pros**: No Sort step (faster than SortMerge if it fits).
- **Cons**: OOM if the hash map doesn't fit in memory.

---

## 3. The Invisible Killer: Partitioning

**The Goldilocks Problem**:
- **Too Few Partitions**:
    - Low parallelism (cores sitting idle).
    - OOMs (huge partitions don't fit in memory).
- **Too Many Partitions**:
    - Scheduler overhead (tracking 1 million tasks takes time).
    - Small file problem (reading 1KB files is slow).

**Rule of Thumb**:
- 128MB per partition (aligned with HDFS blocks).
- 2-4 tasks per core in your cluster.

---

## 4. Active Recall

🛑 **STOP & RECALL**

**Q1: You joined two large tables `A` and `B`. You see a "BroadcastHashJoin" in the UI. What does this imply?**
<details>
<summary>Answer</summary>
Spark (Catalyst) determined that one of the tables was small enough to fit in the broadcast threshold (10MB default) or you explicitly used a `broadcast()` hint.
</details>

**Q2: Why does `repartition()` cause a shuffle but `coalesce()` might not?**
<details>
<summary>Answer</summary>
`repartition()` randomly redistributes data to create balanced partitions (Full Shuffle). `coalesce()` effectively "merges" existing local partitions (no network transfer) to reduce the count. It cannot *increase* partition count.
</details>
