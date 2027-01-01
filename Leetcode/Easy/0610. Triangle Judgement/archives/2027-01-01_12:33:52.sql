SELECT
    x,
    y,
    z,
    CASE
        WHEN x + y <= z OR y + z <= x OR z + x <= y
            THEN 'No'

        WHEN x = y AND y = z
            THEN 'Yes'

        WHEN x = y OR y = z OR z = x
            THEN 'Yes'

        ELSE 'Yes'
    END AS triangle
FROM Triangle;