from implementation.cat_image_processor import CatImageProcessor


def main():
    cat_image = CatImageProcessor()
    cat_image.download_image()
    cat_image.add_images()
    cat_image.sub_images()
    cat_image.to_sting()


if __name__ == '__main__':
    main()
