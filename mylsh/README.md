# mylsh

Community integrations for LangChain with a built-in graphical manual.

mylsh is an independent package derived from
[langchain-community](https://github.com/langchain-ai/langchain-community) 0.4.2
(MIT License, Copyright (c) LangChain). It is not affiliated with or endorsed by
LangChain. Upstream has announced that langchain-community is being sunset.

## Install

    pip install mylsh

## Use

    import mylsh
    mylsh.man()                      # open the manual
    mylsh.man("vectorstores")        # open a sub-package

    from mylsh.document_loaders import TextLoader
    docs = TextLoader("notes.txt").load()

Replace `langchain_community` with `mylsh` in your imports. Most integrations
need their own third-party library, installed separately.

`man()` uses tkinter. On Debian or Kali: `sudo apt install python3-tk`.
Without a display it prints text help instead.

## Author

PARASURAMAN E <g63909731@gmail.com>
https://github.com/Parasuraman24/mylsh
