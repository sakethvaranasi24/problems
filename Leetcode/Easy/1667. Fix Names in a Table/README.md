# Fix Names in a Table

> Easy | 1667 | LeetCode

## Problem Overview

- Platform: LeetCode
- Difficulty: Easy
- Problem ID: 1667
- Tags: Database
- Problem Link: [https://leetcode.com/problems/fix-names-in-a-table/](https://leetcode.com/problems/fix-names-in-a-table/)

## Problem

<p>Table: <code>Users</code></p>

<pre>
+----------------+---------+
| Column Name    | Type    |
+----------------+---------+
| user_id        | int     |
| name           | varchar |
+----------------+---------+
user_id is the primary key (column with unique values) for this table.
This table contains the ID and the name of the user. The name consists of only lowercase and uppercase characters.
</pre>

<p>&nbsp;</p>

<p>Write a solution to fix the names so that only the first character is uppercase and the rest are lowercase.</p>

<p>Return the result table ordered by <code>user_id</code>.</p>

<p>The result format is in the following example.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre>
<strong>Input:</strong> 
Users table:
+---------+-------+
| user_id | name  |
+---------+-------+
| 1       | aLice |
| 2       | bOB   |
+---------+-------+
<strong>Output:</strong> 
+---------+-------+
| user_id | name  |
+---------+-------+
| 1       | Alice |
| 2       | Bob   |
+---------+-------+
</pre>


## Submission

| Item | Value |
| --- | --- |
| Status | Accepted |
| Language | MySQL |
| Runtime | 612 ms (66.39%) |
| Memory | 0B (100.00%) |
| Submission ID | 2226656147 |

---

_Synced with AlgorithmHub_