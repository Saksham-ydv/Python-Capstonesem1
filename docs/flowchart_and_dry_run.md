# Program Flowchart and Dry Run

## Flowchart

```text
             START
               |
       Load accounts from CSV
               |
          Show menu
               |
        Read menu choice
               |
     +---------+----------+
     |         |          |
  Create    Deposit/    Analyse
  account   Withdraw    records
     |         |          |
 Validate   Find account  Clean data
 input      and validate  and calculate
     |         |          |
 Save CSV  Update balance Create charts
     |         |          |
     +---------+----------+
               |
          Exit chosen?
          /        \
        No          Yes
        |            |
     Show menu       END
```

## Dry Run: First Sample Account

| Step | Operation | Calculation | Balance |
|---|---|---:|---:|
| 1 | Opening balance | - | Rs. 10,000 |
| 2 | Deposit | 10,000 + 500 | Rs. 10,500 |
| 3 | Withdrawal | 10,500 - 3,000 | Rs. 7,500 |

The withdrawal is accepted because Rs. 3,000 is less than the available balance of Rs. 10,500.
