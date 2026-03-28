from flask_sqlalchemy import SQLAlchemy
from enum import Enum
from sqlalchemy import String, Boolean, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column

db = SQLAlchemy()

# enums


class MediaTypeEnum(Enum):
    IMAGE = "image"
    VIDEO = "video"


class User(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(
        String(100), nullable=False, unique=True)
    firstname: Mapped[str] = mapped_column(String(100), nullable=False)
    lastname: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(
        String(100), nullable=False, unique=True)

    # relationships back_populates
    followers: Mapped[list['Follower']] = db.relationship(
        'Follower', foreign_keys='Follower.user_to_id', back_populates='user_to')
    following: Mapped[list['Follower']] = db.relationship(
        'Follower', foreign_keys='Follower.user_from_id', back_populates='user_from')
    comments: Mapped[list['Comment']] = db.relationship(
        'Comment', back_populates='author')
    posts: Mapped[list['Post']] = db.relationship(
        'Post', back_populates='author')


class Follower(db.Model):
    user_from_id: Mapped[int] = mapped_column(
        db.ForeignKey('user.id'), primary_key=True)
    user_to_id: Mapped[int] = mapped_column(
        db.ForeignKey('user.id'), primary_key=True)
    user_from: Mapped['User'] = db.relationship(
        'User', foreign_keys=[user_from_id], back_populates='following')
    user_to: Mapped['User'] = db.relationship(
        'User', foreign_keys=[user_to_id], back_populates='followers')


class Media(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    type_media: Mapped[MediaTypeEnum] = mapped_column(
        SAEnum(MediaTypeEnum), nullable=False)
    url: Mapped[str] = mapped_column(String(255), nullable=False)
    post_id: Mapped[int] = mapped_column(
        db.ForeignKey('post.id'), nullable=False)
    post: Mapped['Post'] = db.relationship(
        'Post', back_populates='media')


class Post(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        db.ForeignKey('user.id'), nullable=False)
    author: Mapped['User'] = db.relationship('User', back_populates='posts')
    media: Mapped[list['Media']] = db.relationship(
        'Media', back_populates='post')
    comments: Mapped[list['Comment']] = db.relationship(
        'Comment', back_populates='post')


class Comment(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    comment_text: Mapped[str] = mapped_column(String(255), nullable=False)
    author_id: Mapped[int] = mapped_column(
        db.ForeignKey('user.id'), nullable=False)
    post_id: Mapped[int] = mapped_column(
        db.ForeignKey('post.id'), nullable=False)
    author: Mapped['User'] = db.relationship('User', back_populates='comments')
    post: Mapped['Post'] = db.relationship('Post', back_populates='comments')
