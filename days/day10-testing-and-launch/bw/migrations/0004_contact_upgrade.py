# Day 5: upgrade ContactModel.
# Django asked "what date should old messages get?" and we answered timezone.now.
import django.utils.timezone
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("bw", "0003_delete_sitedatamodel"),
    ]

    operations = [
        migrations.AlterModelOptions(name="contactmodel", options={"ordering": ["-created_at"]}),
        migrations.AddField(
            model_name="contactmodel",
            name="created_at",
            field=models.DateTimeField(auto_now_add=True, default=django.utils.timezone.now),
            preserve_default=False,
        ),
        migrations.AddField(
            model_name="contactmodel",
            name="is_read",
            field=models.BooleanField(default=False),
        ),
        migrations.AlterField(
            model_name="contactmodel",
            name="db_user_email",
            field=models.EmailField(max_length=100),
        ),
        migrations.AlterField(
            model_name="contactmodel",
            name="db_user_msg",
            field=models.TextField(),
        ),
    ]
