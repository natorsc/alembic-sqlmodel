# Alembic + SQLModel

[![natorsc - alembic-sqlmodel](https://img.shields.io/static/v1?label=natorsc&message=alembic-sqlmodel&color=blue&logo=github)](https://github.com/natorsc/alembic-sqlmodel)
[![stars - alembic-sqlmodel](https://img.shields.io/github/stars/natorsc/alembic-sqlmodel?style=social)](https://github.com/natorsc/alembic-sqlmodel)
[![forks - alembic-sqlmodel](https://img.shields.io/github/forks/natorsc/alembic-sqlmodel?style=social)](https://github.com/natorsc/alembic-sqlmodel)
[![License MIT](https://img.shields.io/static/v1?label=License&message=MIT&color=blue)](./LICENSE)

## ✨ About this project

Example of using Alembic with the SQLModel ORM.

If this content has helped you, please consider making a donation. Your support makes a real difference and helps the project grow! 💙

## 🛠 Technologies used

[![Python](https://img.shields.io/badge/-Python-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Alembic](https://img.shields.io/badge/-Alembic-blue?logo=alembic&logoColor=white)](https://alembic.sqlalchemy.org/en/latest/)
[![SQLModel](https://img.shields.io/badge/-SQLModel-blue?logo=sqlmodel&logoColor=white)](https://sqlmodel.tiangolo.com/)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)

## 👨‍💻 Author

Crafted with 💙 by Renato Cruz. Got questions or feedback? Reach out anytime!

[![Email](https://img.shields.io/badge/-Email-blueviolet?logo=gmail&logoColor=white)](mailto:natorsc@gmail.com)

What I'm listening to while I code or study 😎🎵:

[![Spotify](https://img.shields.io/badge/-Spotify-darkgreen?logo=spotify&logoColor=white)](https://open.spotify.com/playlist/1xf3u29puXlnrWO7MsaHL5)

## 💝 Support This Project

Your donation keeps this project alive and helps me continue creating and sharing useful content.

### GitHub Sponsors

[https://github.com/sponsors/natorsc/](https://github.com/sponsors/natorsc/)

### Pix (Brazil)

`b1839493-2afe-484d-9272-82a3e402b36f`

---

## Errors

### NameError: name 'sqlmodel' is not defined.

To fix the error:

```bash
sa.Column('name', sqlmodel.sql.sqltypes.AutoString(length=30), nullable=False),
                  ^^^^^^^^
NameError: name 'sqlmodel' is not defined.
```

Import the `sqlmodel` into the `script.py.mako` file.

Example:

```mako
"""${message}

Revision ID: ${up_revision}
Revises: ${down_revision | comma,n}
Create Date: ${create_date}

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
# To fix the error:
# sa.Column('name', sqlmodel.sql.sqltypes.AutoString(length=30), nullable=False),
#                    ^^^^^^^^
# NameError: name 'sqlmodel' is not defined.
import sqlmodel
${imports if imports else ""}

# revision identifiers, used by Alembic.
revision: str = ${repr(up_revision)}
down_revision: Union[str, Sequence[str], None] = ${repr(down_revision)}
branch_labels: Union[str, Sequence[str], None] = ${repr(branch_labels)}
depends_on: Union[str, Sequence[str], None] = ${repr(depends_on)}


def upgrade() -> None:
    """Upgrade schema."""
    ${upgrades if upgrades else "pass"}


def downgrade() -> None:
    """Downgrade schema."""
    ${downgrades if downgrades else "pass"}
```
