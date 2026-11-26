%{
#include <stdio.h>
#include <stdlib.h>
int yylex(void);
void yyerror(const char *s);
%}

%define parse.trace
%define parse.error verbose

%token NUMBER
%left '+' '-'
%left '*' '/'
%precedence UMINUS

%%
input:
      expression '\n'   { printf("Valid expression\n"); }
    | expression       { printf("Valid expression\n"); }
    ;

expression:
      expression '+' expression
    | expression '-' expression
    | expression '*' expression
    | expression '/' expression
    | '-' expression %prec UMINUS
    | '(' expression ')'
    | NUMBER
    ;
%%

int yylex(void) {
    int c;
    while ((c = getchar()) == ' ' || c == '\t') {}
    if (c == EOF) return 0;
    if (c == '\n') return c;
    if (c >= '0' && c <= '9') {
        while ((c = getchar()) >= '0' && c <= '9') {}
        if (c != EOF) ungetc(c, stdin);
        return NUMBER;
    }
    return c;
}

void yyerror(const char *s) {
    fprintf(stderr, "Syntax error: %s\n", s);
}

int main(void) {
    extern int yydebug;
    yydebug = 1;
    return yyparse();
}
