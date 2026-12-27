# Design: Song & Album (`2-object.py`)

## 1. Class diagram

```mermaid
classDiagram
    direction LR

    class Song {
        +title: str
        +length: int
        +__init__(title: str, length: int)
        +get_title() str
        +get_length() int
    }

    class Album {
        +songs: list~Song~
        +__init__(songs: list~Song~)
        +total_length() int
        +print_songs() None
    }

    Album "1" o-- "*" Song : songs
```


**Quan hệ:** `Album` *chứa* (aggregation `◇`) nhiều `Song`. Các `Song` được tạo
bên ngoài (`song_list`) rồi truyền vào `Album`, nên `Song` vẫn tồn tại độc lập
với `Album`.

## 2. Object diagram (dữ liệu lúc chạy)

```text
album_kim : Album
└── songs ─┬─ Song(title="Prelude",       length=100)
           ├─ Song(title="Happy",         length=100)
           ├─ Song(title="Kachiusa",      length=150)
           ├─ Song(title="ALoha",         length=200)
           └─ Song(title="My Kim golden", length=150)
                                          ──────────
                          total_length() =    700 giây
```

## 3. Luồng gọi hàm

```mermaid
sequenceDiagram
    participant Main as Chương trình
    participant A as album_kim : Album
    participant S as song : Song

    Main->>A: Album(songs=song_list)
    Main->>A: total_length()
    loop mỗi song trong songs
        A->>S: get_length()
        S-->>A: length
    end
    A-->>Main: 700

    Main->>A: print_songs()
    loop mỗi song trong songs
        A->>S: get_title(), get_length()
        S-->>A: title, length
        A->>Main: print("Song name: ... - last for ... seconds")
    end
```

## 4. Mô tả thuộc tính & phương thức

### `Song`

| Thành phần          | Kiểu  | Ý nghĩa                     |
| ------------------- | ----- | --------------------------- |
| `title`             | `str` | Tên bài hát                 |
| `length`            | `int` | Độ dài bài hát (giây)       |
| `get_title()`       | `str` | Trả về tên bài hát          |
| `get_length()`      | `int` | Trả về độ dài bài hát       |

### `Album`

| Thành phần          | Kiểu         | Ý nghĩa                                         |
| ------------------- | ------------ | ----------------------------------------------- |
| `songs`             | `list[Song]` | Danh sách bài hát trong album                   |
| `total_length()`    | `int`        | Cộng `get_length()` của mọi bài → tổng số giây  |
| `print_songs()`     | `None`       | In mỗi bài 1 dòng: tên + độ dài                 |

## 5. Output mong đợi

```text
Song title: Happy new year
Total length of the album: 700 seconds
Songs in the album:
Song name: Prelude - last for 100 seconds
Song name: Happy - last for 100 seconds
Song name: Kachiusa - last for 150 seconds
Song name: ALoha - last for 200 seconds
Song name: My Kim golden - last for 150 seconds
```
