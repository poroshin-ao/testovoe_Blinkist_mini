class Book {
  final int id;
  final String title;
  final String author;
  final String imageUrl;
  final String audioUrl;
  final String summary;

  Book({
    required this.id,
    required this.title,
    required this.author,
    required this.imageUrl,
    required this.audioUrl,
    required this.summary,
  });

  factory Book.fromJson(Map<String, dynamic> json) {
    return Book(
      id: json['id'],
      title: json['title'],
      author: json['author'],
      imageUrl: json['image_url'],
      audioUrl: json['audio_url'],
      summary: json['summary'],
    );
  }
}