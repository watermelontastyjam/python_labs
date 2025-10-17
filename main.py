from implementation import CatImageProcessor
def main():
    cat_image = CatImageProcessor.CatImageProcessor()
    cat_image.download_image()
    cat_image.process_image()


if __name__ == '__main__':
    main()