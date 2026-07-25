import { Bell, Moon, Search } from "lucide-react";
import { Input } from "@/components/ui/input";

export default function AppHeader() {
  return (
    <header className="flex h-16 items-center justify-between border-b px-8">

      <div className="relative w-full max-w-md">
        <Search
          className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted-foreground"
        />

        <Input
          placeholder="Search transactions..."
          className="pl-10"
        />
      </div>

      <div className="flex items-center gap-4">
        <Moon className="h-5 w-5" />
        <Bell className="h-5 w-5" />
        <span>RS</span>
      </div>

    </header>
  );
}