# Triangle Judgement

> Easy | 0610 | LeetCode

## Problem Overview

- Platform: LeetCode
- Difficulty: Easy
- Problem ID: 0610
- Tags: Database
- Problem Link: [https://leetcode.com/problems/triangle-judgement/](https://leetcode.com/problems/triangle-judgement/)

## Problem

<p>Table: <code>Triangle</code></p>

<pre>
+-------------+------+
| Column Name | Type |
+-------------+------+
| x           | int  |
| y           | int  |
| z           | int  |
+-------------+------+
In SQL, (x, y, z) is the primary key column for this table.
Each row of this table contains the lengths of three line segments.
</pre>

<p>&nbsp;</p>

<p>Report for every three line segments whether they can form a triangle.</p>

<p>Return the result table in <strong>any order</strong>.</p>

<p>The&nbsp;result format is in the following example.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> 
Triangle table:
+----+----+----+
| x  | y  | z  |
+----+----+----+
| 13 | 15 | 30 |
| 10 | 20 | 15 |
+----+----+----+
<strong>Output:</strong> 
+----+----+----+----------+
| x  | y  | z  | triangle |
+----+----+----+----------+
| 13 | 15 | 30 | No       |
| 10 | 20 | 15 | Yes      |
+----+----+----+----------+
</pre>


## Submission

| Item | Value |
| --- | --- |
| Status | Accepted |
| Language | MySQL |
| Runtime | 319 ms (30.45%) |
| Memory | 0B (100.00%) |
| Submission ID | 2229184829 |

---

_Synced with AlgorithmHub_