from django.db import models

from accounts.models import CustomUser

class Category(models.Model):
    title = models.CharField(
        verbose_name='カテゴリ',
        max_length=20
        )

    def __str__(self):
        return self.title

class PhotoPost(models.Model):
    user = models.ForeignKey(
        CustomUser,
        verbose_name='ユーザー',
        on_delete=models.CASCADE
        )
    #CASCADEはユーザーと一緒にその関連データ（ユーザーの投稿データなど）をすべて同時に削除する
    category = models.ForeignKey(
        Category,
        verbose_name='カテゴリ',
        on_delete=models.PROTECT
        )
    #PROTECTはカテゴリに関連するデータある限りそのカテゴリを削除できなくする。
    #つまり勝手に登録したカテゴリが消えることはないようにしている
    title = models.CharField(
        verbose_name='タイトル',
        max_length=200
        )
    comment = models.TextField(
        verbose_name='コメント'
        )
    image1 = models.ImageField(
        verbose_name='イメージ１',
        upload_to='photos',
        blank=True,
        null=True)
    image2 = models.ImageField(
        verbose_name='イメージ２',
        upload_to='photos',
        blank=True,
        null=True
        )
    #blank=Trueは空白でもよいnull=Trueは無を保存してもよいの意味
    posted_at = models.DateTimeField(
        verbose_name='投稿日時',
        auto_now_add=True
        )

    def __str__(self):
        return self.title
