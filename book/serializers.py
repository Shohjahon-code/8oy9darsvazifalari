from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Book, Comment





class BookSerializer(serializers.ModelSerializer):
    comment = serializers.CharField(source='comment.name')
    
    class Meta:
        model = Book
        fields = '__all__'

    def validate_name(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harf katta bolishi kerak")
        if not value.isalpha():
            raise serializers.ValidationError("Faqat harflar blishi kerak")
        return value

    def validate_title(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harf katta bolishi kerak")
        return value

    def validate_page(self, value):
        if value <= 0:
            raise serializers.ValidationError("0 dan katta boladi")
        return value
    
    def create(self, validated_data):
        print(validated_data)





class CommentSerializer(serializers.ModelSerializer):
    
    books = BookSerializer(many=True, read_only=True)

    books = serializers.StringRelatedField(many=True)
    books = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    books = serializers.HyperlinkedRelatedField(many=True, read_only=True, view_name = 'book-detail')
    books = serializers.SlugRelatedField(many=True, read_only=True, slug_field = 'name')
    url = serializers.HyperlinkedIdentityField(view_name = 'course-detail')


    class Meta:
        model = Comment
        fields = ('id', 'name', 'description', 'is_sticker')
        read_only_fields = ('id', 'created_at')

    def validate_name(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harf katta bolishi kerak ")
        if not value.isalpha():
            raise serializers.ValidationError("Faqat harflar bolishi kerak")
        return value

    def validate_description(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Bosh harf katta bolishi kerak")
        return value
    

    def validate_sticker(self, value):
        return value
    

    def create(self, validated_data):
        books = validated_data.pop('books')
        comment = Comment.objects.create(**validated_data)
        book_list = []
        for book in books:
            book_list.append(Book(**book, comment=comment))
        return comment




