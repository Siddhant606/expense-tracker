import { Wallet } from "lucide-react";

export default function Logo() {
  return (
    <div className="flex items-center gap-3">
      <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-primary text-primary-foreground shadow-sm">
        <Wallet className="h-5 w-5" />
      </div>

      <div className="flex flex-col">
        <span className="text-lg font-bold tracking-tight">
          ExpenseTracker
        </span>

        <span className="text-xs text-muted-foreground">
          Personal Finance
        </span>
      </div>
    </div>
  );
}