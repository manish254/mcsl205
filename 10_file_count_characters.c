#include <stdio.h>

int main() {
    FILE *file;
    char filename[100], ch;
    int count = 0;

    printf("=== File: Count Characters ===\n");
    printf("Enter output file name (e.g. data.txt): ");
    scanf("%99s", filename);

    file = fopen(filename, "w");
    if (file == NULL) {
        printf("Could not create file.\n");
        return 1;
    }

    while (getchar() != '\n');

    printf("Type your text, then finish with EOF.\n");
    printf("Windows: Ctrl+Z then Enter | Linux/macOS: Ctrl+D\n");

    while ((ch = getchar()) != EOF) {
        fputc(ch, file);
        count++;
    }

    fclose(file);
    printf("Characters written = %d\n", count);

    return 0;
}