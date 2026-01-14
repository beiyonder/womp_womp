# Module 3: Data Abstractions: RDDs vs. DataFrames
**Concept**: The Tradeoff between Control and Optimization

## 1. What are we actually manipulating?
- **RDD (Resilient Distributed Dataset)**: A distributed collection of JVM objects (e.g., `RDD[Person]`).
- **DataFrame**: A distributed collection of `Row` objects with a known schema (Internally `Dataset[Row]`).
- **Dataset**: Strong typing + Spark SQL optimization (e.g., `Dataset[Person]`).

## 2. The Golden Rule of Modern Spark
> **"Do not use RDDs unless you have a gun to your head."**

Why? Because RDDs are **opaque** to Spark.
- **RDD**: "Spark, take this Java Object `Person`, run this arbitrary Python function `lambda x: x.age + 1` on it."
    - Spark cannot optimize this. It just behaves like a dumb distributed loop.
    - Python Serialization (Pickling) kills performance in PySpark.
- **DataFrame**: "Spark, add 1 to the column 'age'."
    - Catalyst knows 'age' is an integer. It generates efficient bytecode (Tungsten).

---

## 3. The Performance Gap: Serialization
This is the hidden killer.

### With RDDs (PySpark)
1.  Data sits in JVM heap.
2.  Spark serializes data to send to Python worker (via Socket).
3.  Python worker deserializes data.
4.  Python runs `func`.
5.  Python serializes result.
6.  JVM reads result.
**Result**: Massive CPU waste.

### With DataFrames
1.  Data sits in Off-Heap memory (Tungsten binary format).
2.  Operation happens directly on binary data (C++ style efficiency).
3.  No "Python" execution at all for standard operators (it's just a query plan API).

---

## 4. When TO use RDDs?
It’s rare, but valid:
1.  **Unstructured Data**: You have raw text/logs that don't fit a tabular schema.
2.  **Complex Custom Logic**: You need to do something highly recursive or graph-like that SQL can't express easily (though `GraphFrames` exists).
3.  **Low-level Partition Control**: You need `mapPartitions` to initialize a heavy connection object (Database Connection) once per partition.

---

## 5. Active Recall

🛑 **STOP & RECALL**

**Q1: Why is `df.filter(df.age > 10)` faster than `rdd.filter(lambda x: x.age > 10)` in PySpark?**
<details>
<summary>Answer</summary>
The DataFrame version runs entirely inside the JVM/Tungsten engine. The RDD version must serialize every single record, send it to a Python process, run the lambda, and send it back.
</details>

**Q2: Does using Datasets (`Dataset[T]`) in Scala incur overhead compared to DataFrames?**
<details>
<summary>Answer</summary>
Yes. To treat data as a Typed Object (e.g., `Person`), Spark must deserialize the Tungsten binary row into a JVM Object. This "serialization/deserialization" cost exists every time you access the object. DataFrames (Untyped Row) avoid this.
</details>
