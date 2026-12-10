import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('post', '0003_tip_img_tip_tip_tip_game'),
    ]

    operations = [
        migrations.SeparateDatabaseAndState(

            # Modifications réelles dans MySQL
            database_operations=[
                migrations.RunSQL(
                    sql="""
                        ALTER TABLE post_tip
                        MODIFY COLUMN tip_game_id BIGINT NOT NULL,
                        ADD CONSTRAINT post_tip_tip_game_id_fk
                        FOREIGN KEY (tip_game_id)
                        REFERENCES post_game(id);
                    """,
                    reverse_sql="""
                        ALTER TABLE post_tip
                        DROP FOREIGN KEY post_tip_tip_game_id_fk,
                        MODIFY COLUMN tip_game_id VARCHAR(40) NOT NULL;
                    """
                ),
            ],

            # Modifications de l'état connu par Django
            state_operations=[
                migrations.CreateModel(
                    name='Game',
                    fields=[
                        (
                            'id',
                            models.BigAutoField(
                                auto_created=True,
                                primary_key=True,
                                serialize=False,
                                verbose_name='ID'
                            )
                        ),
                        (
                            'game_name',
                            models.CharField(max_length=60, unique=True)
                        ),
                        (
                            'img_game',
                            models.ImageField(
                                blank=True,
                                null=True,
                                upload_to='media/'
                            )
                        ),
                    ],
                ),
                migrations.AlterField(
                    model_name='tip',
                    name='tip_game',
                    field=models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name='tips',
                        to='post.game',
                    ),
                ),
            ],
        ),
    ]

    