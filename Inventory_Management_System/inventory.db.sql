BEGIN TRANSACTION;
CREATE TABLE IF NOT EXISTS "products" (
	"product_id"	INTEGER,
	"name"	TEXT NOT NULL,
	"category"	TEXT,
	"quantity"	INTEGER,
	"price"	REAL,
	"reorder_level"	INTEGER,
	PRIMARY KEY("product_id" AUTOINCREMENT)
);
INSERT INTO "products" VALUES (2,'Oil','Grocery',28,100.0,20);
INSERT INTO "products" VALUES (3,'Milk','Grocery',40,37.0,20);
INSERT INTO "products" VALUES (5,'Apple','Fruits',30,7.0,20);
INSERT INTO "products" VALUES (6,'Carrots','Vegetables',30,5.0,20);
INSERT INTO "products" VALUES (7,'Bananas','Fruits',30,5.0,20);
INSERT INTO "products" VALUES (8,'Chocolates','Grocery',100,5.0,20);
INSERT INTO "products" VALUES (9,'Nuts','Snacks',40,10.0,20);
INSERT INTO "products" VALUES (10,'Biscuits','Snacks',40,10.0,15);
INSERT INTO "products" VALUES (11,'Rice','Grocery',50,1000.0,15);
COMMIT;
