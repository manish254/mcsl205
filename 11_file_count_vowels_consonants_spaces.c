#include <stdio.h>
#include <ctype.h>

int main() {
    FILE *file;
    char filename[100], ch;
    int vowels = 0, consonants = 0, spaces = 0;

    printf("=== File: Count Vowels, Consonants and Spaces ===\n");
    printf("Enter output file name (e.g. data.txt): ");
    scanf("%99s", filename);

    file = fopen(filename, "w+");
    if (file == NULL) {
        printf("Could not create file.\n");
        return 1;
    }

    while (getchar() != '\n');

    printf("Type your sentences, then finish with EOF.\n");
    printf("Windows: Ctrl+Z then Enter | Linux/macOS: Ctrl+D\n");

    while ((ch = getchar()) != EOF)
        fputc(ch, file);

    rewind(file);

    while ((ch = fgetc(file)) != EOF) {
        if (ch == ' ')
            spaces++;
        else if (isalpha((unsigned char)ch)) {
            ch = tolower((unsigned char)ch);

            if (ch == 'a' || ch == 'e' || ch == 'i' ||
                ch == 'o' || ch == 'u')
                vowels++;
            else
                consonants++;
        }
    }

    fclose(file);

    printf("Vowels = %d\n", vowels);
    printf("Consonants = %d\n", consonants);
    printf("Spaces = %d\n", spaces);

    return 0;
}