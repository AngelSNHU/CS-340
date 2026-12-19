# CS-340

## Project Two Reflection

### How do I write programs that are easy to read and change?

I tried to give each part of my code a specific job and name things so I could tell what they'd do when I came back to them later. For Project Two, I reused the CRUD module I made in Project One. The module handled the connection to MongoDB, so when I needed records for the dashboard, I could just call read() and give it a filter. That made it easier to be able to change what the dashboard searched for without messing with the database connection. I could use that same module for another shelter dashboard or a tool that adds or updates animal records.

### How do I approach a problem as a computer scientist?

I started by looking at what Grazioso Salvare wanted for each rescue type. I took the breed, age, and sex requirements and turned them into filters I could test one at a time. For example, I checked how many dogs matched the water rescue filter and looked at a few of the results before I connected it to the dashboard. In earlier assignments, I usually tested one piece of code at a time. Here, I also had to check what happened to the table, chart, and map when I changed a filter. For another client, I’d start by asking what they need to find, check that the database has that information, and test a few searches before building the dashboard.

### What do computer scientists do, and why does it matter?

Computer scientists figure out people needs and problems, then build digital tools that solve those problems. For Grazioso Salvare, I made a dashboard where staff can pick a rescue type and see which dogs match. They can also see which breeds show up most often in the results and click a row to see the dog’s recorded location on the map. That saves them time going through shelter records and gives them a smaller list of dogs to look into.
