
-- 2A: 2000 оноос өмнөх номын нэр, он болон зохиолчийн нэрийг олох.
SELECT book.title, book.year, author.name
FROM book
JOIN author ON book.author_id = author.id
WHERE book.year < 2000
ORDER BY book.year;


-- 2B: 5 дугаартай номын нэр, он, төлөв болон зохиолчийн нэрийг олох.
SELECT book.title, book.year, book.borrowed, author.name
FROM book
JOIN author ON book.author_id = author.id
WHERE book.id = 5;


-- 2C: Ганбат зохиолчийн номуудын нэр, он болон зохиолчийн нэрийг олох.
SELECT book.title, book.year, author.name
FROM book
JOIN author ON book.author_id = author.id
WHERE author.name = 'Ганбат'
ORDER BY book.year;


-- 2D: ON нөхцөлгүй JOIN ашиглахад гарах алдааг турших.
SELECT book.title, author.name
FROM book
JOIN author;


-- 2E: Зээл авсан гишүүн болон номын мэдээллийг олох.
SELECT member.name, book.title
FROM loan
JOIN book ON loan.book_id = book.id
JOIN member ON loan.member_id = member.id
ORDER BY member.name, book.title;
