# Module 2: Spark SQL Internals (Catalyst & Tungsten)
**Concept**: The Logical & Physical Optimization Engines

If you used Spark pre-2.0 (RDDs), you were the optimizer. You had to tell Spark exactly how to join, how to group, and what object to use.
With Spark SQL (DataFrames/Datasets), you tell Spark *what* you want, and the **Catalyst Optimizer** decides *how* to do it.

---

## 1. The Catalyst Pipeline: From Query to RDDs

Every time you run `df.select(...).join(...)`, your code goes through four distinct phases.

```mermaid
graph TD
    A[Unresolved Logical Plan] -->|Analysis| B[Resolved Logical Plan]
    B -->|Logical Optimization| C[Optimized Logical Plan]
    C -->|Physical Planning| D[Physical Plan]
    D -->|Cost Model Selection| E[Selected Physical Plan]
    E -->|Code Generation| F[RDDs / Bytecode]
```

### Phase 1: Analysis (The "Does it exist?" Phase)
- **Input**: Unresolved Logical Plan (e.g., "SELECT name FROM users").
- **Action**: Check the Catalog. Does the table `users` exist? Does column `name` exist? Are the types compatible?
- **Output**: Resolved Logical Plan.

### Phase 2: Logical Optimization (The "Rule Application" Phase)
- **Action**: Apply standard optimization rules that don't depend on the physical cluster.
    - **Predicate Pushdown**: Move `filter()` as close to the source as possible.
    - **Projection Pruning**: Only read the columns you actually need.
    - **Constant Folding**: Turn `1 + 1` into `2`.
- **Output**: Optimized Logical Plan.

### Phase 3: Physical Planning (The "Strategy" Phase)
- **Action**: Determine *how* to execute the logic physically.
    - Join? -> Broadcast Hash Join? Sort Merge Join? Shuffle Hash Join?
    - Aggregation? -> Hash Aggregate? Sort Aggregate?
- **Cost Model**: Catalyst generates multiple physical plans and picks the cheapest one (CBO - Cost Based Optimizer) based on statistics (row counts, min/max values).
- **Output**: Selected Physical Plan.

### Phase 4: Code Generation (Tungsten)
- **Action**: Turn the physical plan into Java Bytecode.

---

## 2. Project Tungsten: Why Spark SQL is Faster than You

Tungsten is the backend engine designed to get "close to the metal". It focuses on two things: **Memory Management** and **CPU Efficiency**.

### A. Explicit Memory Management (Off-Heap)
- **Problem**: Java Objects have huge overhead. A 4-byte string `"abcd"` might take 48 bytes in the JVM header. Garbage Collection (GC) pauses kill performance.
- **Solution**: Tungsten manages memory explicitly using `sun.misc.Unsafe` (like C++ `malloc`). It creates direct memory pages and stores data in a compact binary format known as **UnsafeRow**.
- **Result**: No GC overhead for data storage. Extremely dense memory usage.

### B. Whole-Stage Code Generation (WSCG)
- **Problem**: Standard execution iterates row-by-row, function-by-function. This is too many virtual function calls (slow).
- **Solution**: Spark collapses the entire query chain into a single `while` loop, generating optimized Java bytecode on the fly (using Janino).
- **Analogy**: Instead of passing a bucket of water down a line of 10 people (function calls), one person runs the whole distance (WSCG).

---

## 3. Reading the `explain()` Plan

You cannot call yourself a Senior Spark Engineer if you can't read an Explain Plan.

```python
df.join(df2, "id").explain(True) # True shows all plans
```

**Key keywords to look for:**
1.  **PushedFilters**: checks if your filter actually hit the database/parquet file.
2.  **BroadcastHashJoin**: The fast join (no shuffle).
3.  **SortMergeJoin**: The scalable join (requires shuffle).
4.  **Exchange**: A **Shuffle**. (Expensive!)
5.  **WholeStageCodegen**: Indicates Tungsten is active.

---

## 4. Mental Model: The Optimizer's Limits

Catalyst is smart, but it's not magic. It relies on **Statistics**.
- If Spark doesn't know how big your table is, it defaults to standard execution (SortMergeJoin).
- **Optimization Tip**: `ANALYZE TABLE tablename COMPUTE STATISTICS` helps Catalyst make better decisions (like choosing Broadcast join automatically).

---

## 5. Active Recall

🛑 **STOP & RECALL**

**Q1: What is Predicate Pushdown? Why is it "Logical" optimization?**
<details>
<summary>Answer</summary>
It pushes filtering logic down to the data source (e.g., parquet file or database) so we read fewer records. It's "logical" because it doesn't depend on cluster topology—it's always a good idea to read less data.
</details>

**Q2: Why does Tungsten avoid Java Objects?**
<details>
<summary>Answer</summary>
To avoid JVM object overhead (headers, padding) and, more importantly, to avoid Garbage Collection (GC) pauses.
</details>

**Q3: If you see "Exchange" in your physical plan, what is happening?**
<details>
<summary>Answer</summary>
Data is being shuffled (repartitioned) across the network. This is usually a performance bottleneck.
</details>
